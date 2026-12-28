import sys
import html
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QFileDialog, QMessageBox, QProgressBar,
    QTableWidget, QTableWidgetItem, QHeaderView, QGroupBox, QSlider
)
from PyQt5.QtCore import Qt

from detector import analyze_documents, split_sentences
from file_parser import read_file
from reporter import export_csv_report


class PlagiarismDetectorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.last_results = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Plagiarism Detector")
        self.setMinimumSize(1020, 720)

        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(12)

        # Header
        title = QLabel("PLAGIARISM DETECTOR")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("title")
        main_layout.addWidget(title)

        # Side-by-side text areas
        editors_row = QHBoxLayout()

        # Left: Source Document
        source_box = QGroupBox("Original / Source Text")
        source_layout = QVBoxLayout(source_box)
        self.source_edit = QTextEdit()
        self.source_edit.setPlaceholderText("Paste original text here or load a file (.txt, .pdf, .docx)...")
        btn_load_source = QPushButton("Load Source File")
        btn_load_source.clicked.connect(lambda: self.load_document(self.source_edit))
        source_layout.addWidget(self.source_edit)
        source_layout.addWidget(btn_load_source)

        # Right: Submission Document
        target_box = QGroupBox("Submission Text (To Check)")
        target_layout = QVBoxLayout(target_box)
        self.target_edit = QTextEdit()
        self.target_edit.setPlaceholderText("Paste text to check here or load a file (.txt, .pdf, .docx)...")
        btn_load_target = QPushButton("Load Submission File")
        btn_load_target.clicked.connect(lambda: self.load_document(self.target_edit))
        target_layout.addWidget(self.target_edit)
        target_layout.addWidget(btn_load_target)

        editors_row.addWidget(source_box)
        editors_row.addWidget(target_box)
        main_layout.addLayout(editors_row, 2)

        # Controls Row (Sensitivity + Action Buttons)
        controls_row = QHBoxLayout()
        self.threshold_label = QLabel("Sentence Threshold: 65%")
        self.threshold_slider = QSlider(Qt.Horizontal)
        self.threshold_slider.setRange(40, 95)
        self.threshold_slider.setValue(65)
        self.threshold_slider.valueChanged.connect(
            lambda val: self.threshold_label.setText(f"Sentence Threshold: {val}%")
        )

        self.check_btn = QPushButton("Check Plagiarism")
        self.check_btn.setObjectName("checkBtn")
        self.check_btn.clicked.connect(self.run_check)

        self.export_btn = QPushButton("Export CSV Report")
        self.export_btn.setEnabled(False)
        self.export_btn.clicked.connect(self.export_report)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_all)

        controls_row.addWidget(self.threshold_label)
        controls_row.addWidget(self.threshold_slider, 1)
        controls_row.addSpacing(20)
        controls_row.addWidget(self.check_btn)
        controls_row.addWidget(self.export_btn)
        controls_row.addWidget(self.clear_btn)
        main_layout.addLayout(controls_row)

        # Score Bars Row
        scores_box = QGroupBox("Similarity Breakdown")
        scores_layout = QHBoxLayout(scores_box)

        self.overall_bar = self.make_score_widget(scores_layout, "Overall Score")
        self.tfidf_bar = self.make_score_widget(scores_layout, "TF-IDF Lexical")
        self.coverage_bar = self.make_score_widget(scores_layout, "Sentence Coverage")
        main_layout.addWidget(scores_box)

        # Matches Table
        self.matches_table = QTableWidget(0, 4)
        self.matches_table.setHorizontalHeaderLabels(
            ["Severity", "Match %", "Submission Sentence", "Closest Source Sentence"]
        )
        self.matches_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.matches_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.matches_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.matches_table.setEditTriggers(QTableWidget.NoEditTriggers)
        main_layout.addWidget(self.matches_table, 1)

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
                font-family: calibri;
                font-size: 15px;
            }
            QLabel#title {
                font-size: 26px;
                font-weight: bold;
                color: #00e5ff;
            }
            QGroupBox {
                border: 1px solid #333333;
                border-radius: 8px;
                margin-top: 8px;
                padding-top: 10px;
                font-weight: bold;
            }
            QTextEdit {
                background-color: #1e1e1e;
                border: 1px solid #333333;
                border-radius: 6px;
                padding: 8px;
                color: white;
            }
            QPushButton {
                background-color: #2c2c2c;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover:enabled {
                background-color: #3d3d3d;
            }
            QPushButton#checkBtn {
                background-color: #1b5e20;
            }
            QPushButton#checkBtn:hover:enabled {
                background-color: #2e7d32;
            }
            QPushButton:disabled {
                background-color: #1a1a1a;
                color: #555555;
            }
            QTableWidget {
                background-color: #1a1a1a;
                gridline-color: #333333;
                border: 1px solid #333333;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #242424;
                color: white;
                padding: 6px;
                border: 1px solid #333333;
                font-weight: bold;
            }
            QProgressBar {
                background-color: #1e1e1e;
                border: 1px solid #333333;
                border-radius: 6px;
                text-align: center;
                height: 22px;
            }
        """)

    def make_score_widget(self, parent_layout, label_text):
        container = QVBoxLayout()
        lbl = QLabel(label_text)
        lbl.setAlignment(Qt.AlignCenter)
        bar = QProgressBar()
        bar.setValue(0)
        bar.setFormat("0.0%")
        container.addWidget(lbl)
        container.addWidget(bar)
        parent_layout.addLayout(container)
        return bar

    def update_bar_style(self, bar, value):
        bar.setValue(int(value))
        bar.setFormat(f"{value:.1f}%")
        if value >= 60:
            color = "#b71c1c"  # Red
        elif value >= 30:
            color = "#f9a825"  # Amber
        else:
            color = "#1b5e20"  # Green
        bar.setStyleSheet(
            f"QProgressBar::chunk {{ background-color: {color}; border-radius: 5px; }}"
        )

    def load_document(self, text_edit):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Document",
            "",
            "Documents (*.txt *.pdf *.docx);;All Files (*)",
        )
        if not file_path:
            return

        try:
            content = read_file(file_path)
            text_edit.setPlainText(content)
        except Exception as e:
            QMessageBox.critical(self, "File Error", f"Could not read file:\n{e}")

    def highlight_submission(self, raw_text, matches):
        match_map = {m["target"]: m["severity"] for m in matches}
        sentences = split_sentences(raw_text)
        parts = []

        for s in sentences:
            safe = html.escape(s)
            severity = match_map.get(s)
            if severity == "High":
                parts.append(f'<span style="background-color:#7f1d1d; color:white;">{safe}</span>')
            elif severity == "Medium":
                parts.append(f'<span style="background-color:#78350f; color:white;">{safe}</span>')
            else:
                parts.append(safe)

        self.target_edit.setHtml(" ".join(parts))

    def run_check(self):
        source = self.source_edit.toPlainText().strip()
        target = self.target_edit.toPlainText().strip()

        if not source or not target:
            QMessageBox.warning(self, "Missing Text", "Please provide both source and submission text.")
            return

        threshold = self.threshold_slider.value() / 100.0
        results = analyze_documents(source, target, threshold)
        self.last_results = results

        self.update_bar_style(self.overall_bar, results["overall_score"])
        self.update_bar_style(self.tfidf_bar, results["tfidf_score"])
        self.update_bar_style(self.coverage_bar, results["sentence_coverage"])

        self.highlight_submission(target, results["matches"])

        self.matches_table.setRowCount(len(results["matches"]))
        for row_idx, match in enumerate(results["matches"]):
            self.matches_table.setItem(row_idx, 0, QTableWidgetItem(match["severity"]))
            self.matches_table.setItem(row_idx, 1, QTableWidgetItem(f"{match['score']}%"))
            self.matches_table.setItem(row_idx, 2, QTableWidgetItem(match["target"]))
            self.matches_table.setItem(row_idx, 3, QTableWidgetItem(match["source"]))

        self.export_btn.setEnabled(True)

    def export_report(self):
        if not self.last_results:
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Report", "plagiarism_report.csv", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        try:
            export_csv_report(self.last_results, file_path)
            QMessageBox.information(self, "Saved", f"Report exported to:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Could not save report:\n{e}")

    def clear_all(self):
        self.source_edit.clear()
        self.target_edit.clear()
        self.matches_table.setRowCount(0)
        self.update_bar_style(self.overall_bar, 0)
        self.update_bar_style(self.tfidf_bar, 0)
        self.update_bar_style(self.coverage_bar, 0)
        self.last_results = None
        self.export_btn.setEnabled(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlagiarismDetectorApp()
    window.show()
    sys.exit(app.exec_())