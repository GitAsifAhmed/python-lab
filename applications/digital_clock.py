import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
)
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QFont, QFontDatabase


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.is_24_hour = False
        self.themes = [
            ("Neon Yellow", "#f3fa05"),
            ("Matrix Green", "#00ff41"),
            ("Electric Cyan", "#00e5ff"),
            ("Retro Amber", "#ff9900"),
        ]
        self.theme_index = 0

        self.time_label = QLabel(self)
        self.date_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(600, 400, 680, 260)
        self.setStyleSheet("background-color: #0a0a0a;")

        # Load custom font
        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        font_family = (
            QFontDatabase.applicationFontFamilies(font_id)[0]
            if font_id != -1
            else "Consolas"
        )

        # Time & Date Labels
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setFont(QFont(font_family, 120))

        self.date_label.setAlignment(Qt.AlignCenter)
        self.date_label.setFont(QFont(font_family, 28))

        # Control Buttons
        self.format_btn = QPushButton("Switch to 24H")
        self.theme_btn = QPushButton("Change Color")
        self.pin_btn = QPushButton("Pin on Top: OFF")

        button_style = """
            QPushButton {
                background-color: #1c1c1c;
                color: #cccccc;
                border: 1px solid #333333;
                border-radius: 6px;
                padding: 6px 14px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #2e2e2e;
                color: #ffffff;
            }
        """
        for btn in (self.format_btn, self.theme_btn, self.pin_btn):
            btn.setStyleSheet(button_style)
            btn.setCursor(Qt.PointingHandCursor)

        self.format_btn.clicked.connect(self.toggle_format)
        self.theme_btn.clicked.connect(self.cycle_theme)
        self.pin_btn.clicked.connect(self.toggle_always_on_top)

        # Layouts
        controls_layout = QHBoxLayout()
        controls_layout.addStretch()
        controls_layout.addWidget(self.format_btn)
        controls_layout.addWidget(self.theme_btn)
        controls_layout.addWidget(self.pin_btn)
        controls_layout.addStretch()

        main_layout = QVBoxLayout()
        main_layout.addStretch()
        main_layout.addWidget(self.time_label)
        main_layout.addWidget(self.date_label)
        main_layout.addSpacing(12)
        main_layout.addLayout(controls_layout)
        main_layout.addStretch()
        self.setLayout(main_layout)

        # Apply initial theme and start timer
        self.apply_theme()
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)
        self.update_clock()

    def apply_theme(self):
        _, hex_color = self.themes[self.theme_index]
        self.time_label.setStyleSheet(f"color: {hex_color};")
        self.date_label.setStyleSheet(f"color: {hex_color};")

    def toggle_format(self):
        self.is_24_hour = not self.is_24_hour
        self.format_btn.setText("Switch to 12H" if self.is_24_hour else "Switch to 24H")
        self.update_clock()

    def cycle_theme(self):
        self.theme_index = (self.theme_index + 1) % len(self.themes)
        self.apply_theme()

    def toggle_always_on_top(self):
        is_pinned = bool(self.windowFlags() & Qt.WindowStaysOnTopHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint, not is_pinned)
        self.pin_btn.setText("Pin on Top: ON" if not is_pinned else "Pin on Top: OFF")
        self.show()

    def update_clock(self):
        fmt = "HH:mm:ss" if self.is_24_hour else "hh:mm:ss AP"
        current_time = QTime.currentTime().toString(fmt)
        current_date = QDate.currentDate().toString("dddd, MMM dd, yyyy")

        self.time_label.setText(current_time)
        self.date_label.setText(current_date)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())