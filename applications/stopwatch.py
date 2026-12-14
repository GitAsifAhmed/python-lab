import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QListWidget)
from PyQt5.QtCore import QTimer, QElapsedTimer, Qt


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.elapsed = QElapsedTimer()
        self.saved_time = 0
        self.last_lap = 0
        self.lap_number = 0
        self.running = False

        self.time_label = QLabel("00:00:00.00", self)
        self.start_btn = QPushButton("Start", self)
        self.stop_btn = QPushButton("Stop", self)
        self.lap_btn = QPushButton("Lap", self)
        self.reset_btn = QPushButton("Reset", self)
        self.lap_list = QListWidget(self)
        self.timer = QTimer(self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")
        self.setMinimumWidth(500)

        self.time_label.setAlignment(Qt.AlignCenter)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_btn)
        hbox.addWidget(self.stop_btn)
        hbox.addWidget(self.lap_btn)
        hbox.addWidget(self.reset_btn)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        vbox.addLayout(hbox)
        vbox.addWidget(self.lap_list)
        self.setLayout(vbox)

        # Give buttons object names for custom CSS colors
        self.start_btn.setObjectName("start")
        self.stop_btn.setObjectName("stop")
        self.lap_btn.setObjectName("lap")
        self.reset_btn.setObjectName("reset")

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
                font-family: calibri;
            }
            QLabel {
                font-family: consolas, monospace;
                font-size: 64px;
                font-weight: bold;
                background-color: #1e1e1e;
                border: 1px solid #333333;
                border-radius: 15px;
                padding: 20px;
            }
            QPushButton {
                font-size: 20px;
                font-weight: bold;
                padding: 12px;
                border-radius: 8px;
                background-color: #2c2c2c;
            }
            QPushButton:disabled {
                background-color: #1a1a1a;
                color: #555555;
            }
            QPushButton#start { background-color: #1b5e20; }
            QPushButton#start:hover:enabled { background-color: #2e7d32; }

            QPushButton#stop { background-color: #b71c1c; }
            QPushButton#stop:hover:enabled { background-color: #c62828; }

            QPushButton#lap { background-color: #0d47a1; }
            QPushButton#lap:hover:enabled { background-color: #1565c0; }

            QPushButton#reset:hover:enabled { background-color: #3d3d3d; }

            QListWidget {
                background-color: #1a1a1a;
                border: 1px solid #2e2e2e;
                border-radius: 10px;
                padding: 8px;
                font-family: consolas, monospace;
                font-size: 16px;
                color: #cccccc;
            }
        """)

        self.start_btn.clicked.connect(self.start)
        self.stop_btn.clicked.connect(self.stop)
        self.lap_btn.clicked.connect(self.add_lap)
        self.reset_btn.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

        self.stop_btn.setEnabled(False)
        self.lap_btn.setEnabled(False)

    def current_ms(self):
        if self.running:
            return self.saved_time + self.elapsed.elapsed()
        return self.saved_time

    def format_time(self, total_ms):
        hours = total_ms // 3600000
        minutes = (total_ms % 3600000) // 60000
        seconds = (total_ms % 60000) // 1000
        centiseconds = (total_ms % 1000) // 10
        return f"{hours:02}:{minutes:02}:{seconds:02}.{centiseconds:02}"

    def start(self):
        if not self.running:
            self.elapsed.start()
            self.timer.start(10)
            self.running = True

            self.start_btn.setEnabled(False)
            self.stop_btn.setEnabled(True)
            self.lap_btn.setEnabled(True)

    def stop(self):
        if self.running:
            self.saved_time += self.elapsed.elapsed()
            self.timer.stop()
            self.running = False

            self.start_btn.setText("Resume")
            self.start_btn.setEnabled(True)
            self.stop_btn.setEnabled(False)
            self.lap_btn.setEnabled(False)

    def add_lap(self):
        if self.running:
            total = self.current_ms()
            split = total - self.last_lap
            self.last_lap = total
            self.lap_number += 1

            lap_text = f"Lap {self.lap_number:02}  |  Split: {self.format_time(split)}  |  Total: {self.format_time(total)}"
            self.lap_list.insertItem(0, lap_text)

    def reset(self):
        self.timer.stop()
        self.running = False
        self.saved_time = 0
        self.last_lap = 0
        self.lap_number = 0

        self.time_label.setText("00:00:00.00")
        self.lap_list.clear()

        self.start_btn.setText("Start")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.lap_btn.setEnabled(False)

    def update_display(self):
        self.time_label.setText(self.format_time(self.current_ms()))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())