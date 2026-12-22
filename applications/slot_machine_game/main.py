import sys
import random
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSpinBox, QVBoxLayout, QHBoxLayout, QGridLayout, QInputDialog, QMessageBox)
from PyQt5.QtCore import QTimer, Qt

from engine import (ROWS, COLS, MIN_BET, MAX_BET, MAX_LINES, symbol_value, symbol_colors, machine_spin, check_winnings)
from storage import load_data, save_data


class SlotMachineApp(QWidget):
    def __init__(self):
        super().__init__()
        self.data = load_data()
        self.data["balance"] = 0
        self.spin_timer = QTimer(self)
        self.spin_timer.timeout.connect(self.animate_reels)
        self.spin_ticks = 0
        self.max_ticks = 12
        self.is_spinning = False

        self.cells = []
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Slot Machine")
        self.setMinimumWidth(480)

        # header & balance
        self.title_label = QLabel("SLOT MACHINE", self)
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setObjectName("title")

        self.balance_label = QLabel(f"Balance: ${self.data['balance']}", self)
        self.balance_label.setAlignment(Qt.AlignCenter)
        self.balance_label.setObjectName("balance")

        # reel grid
        grid = QGridLayout()
        grid.setSpacing(10)
        for row in range(ROWS):
            row_cells = []
            for col in range(COLS):
                label = QLabel("-", self)
                label.setAlignment(Qt.AlignCenter)
                label.setFixedSize(110, 90)
                label.setObjectName("cell")
                grid.addWidget(label, row, col)
                row_cells.append(label)
            self.cells.append(row_cells)

        # status label
        self.status_label = QLabel("Press SPIN to play!", self)
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setObjectName("status")

        if self.data["balance"] == 0:
            self.status_label = QLabel("Deposit funds to start playing!", self)
        else:
            self.status_label = QLabel("Press SPIN to play!", self)
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setObjectName("status")

        # paytable info
        paytable_text = "  |  ".join([f"{sym}: {val}x" for sym, val in symbol_value.items()])
        self.paytable_label = QLabel(f"Match 3 across:  {paytable_text}", self)
        self.paytable_label.setAlignment(Qt.AlignCenter)
        self.paytable_label.setObjectName("paytable")

        # control row (Lines & Bet)
        controls = QHBoxLayout()

        lines_label = QLabel("Lines:", self)
        self.lines_input = QSpinBox(self)
        self.lines_input.setRange(1, MAX_LINES)
        self.lines_input.setValue(3)

        bet_label = QLabel("Bet/Line ($):", self)
        self.bet_input = QSpinBox(self)
        self.bet_input.setRange(MIN_BET, MAX_BET)
        self.bet_input.setValue(5)

        controls.addWidget(lines_label)
        controls.addWidget(self.lines_input)
        controls.addSpacing(20)
        controls.addWidget(bet_label)
        controls.addWidget(self.bet_input)

        # buttons 
        buttons = QHBoxLayout()
        self.spin_btn = QPushButton("SPIN", self)
        self.spin_btn.setObjectName("spinBtn")
        self.deposit_btn = QPushButton("Deposit", self)
        self.stats_btn = QPushButton("Stats", self)

        buttons.addWidget(self.spin_btn, 2)
        buttons.addWidget(self.deposit_btn, 1)
        buttons.addWidget(self.stats_btn, 1)

        # layout
        vbox = QVBoxLayout()
        vbox.setSpacing(14)
        vbox.addWidget(self.title_label)
        vbox.addWidget(self.balance_label)
        vbox.addLayout(grid)
        vbox.addWidget(self.status_label)
        vbox.addWidget(self.paytable_label)
        vbox.addLayout(controls)
        vbox.addLayout(buttons)
        self.setLayout(vbox)

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
                font-family: calibri;
                font-size: 16px;
            }
            QLabel#title {
                font-size: 32px;
                font-weight: bold;
                color: #f3fa05;
            }
            QLabel#balance {
                font-size: 22px;
                font-weight: bold;
                color: #00ff41;
            }
            QLabel#cell {
                background-color: #1e1e1e;
                border: 2px solid #333333;
                border-radius: 12px;
                font-family: consolas, monospace;
                font-size: 44px;
                font-weight: bold;
            }
            QLabel#status {
                font-size: 18px;
                font-weight: bold;
                color: #cccccc;
            }
            QLabel#paytable {
                font-size: 14px;
                color: #888888;
            }
            QSpinBox {
                background-color: #1e1e1e;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 4px 8px;
                font-size: 16px;
            }
            QPushButton {
                background-color: #2c2c2c;
                border-radius: 8px;
                padding: 12px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton:hover:enabled {
                background-color: #3d3d3d;
            }
            QPushButton#spinBtn {
                background-color: #1b5e20;
            }
            QPushButton#spinBtn:hover:enabled {
                background-color: #2e7d32;
            }
            QPushButton:disabled {
                background-color: #1a1a1a;
                color: #555555;
            }
        """)

        # connect signals
        self.spin_btn.clicked.connect(self.start_spin)
        self.deposit_btn.clicked.connect(self.add_funds)
        self.stats_btn.clicked.connect(self.show_stats)

        # initial random board
        self.display_board(machine_spin())

    def display_board(self, columns, winning_lines=None):
        if winning_lines is None:
            winning_lines = []

        for row in range(ROWS):
            is_win_row = row in winning_lines
            for col in range(COLS):
                symbol = columns[col][row]
                color = symbol_colors.get(symbol, "white")
                cell = self.cells[row][col]
                cell.setText(symbol)

                if is_win_row:
                    cell.setStyleSheet(
                        f"background-color: #1b5e20; border: 2px solid #00ff41; "
                        f"border-radius: 12px; color: {color}; font-family: consolas, monospace; "
                        f"font-size: 44px; font-weight: bold;"
                    )
                else:
                    cell.setStyleSheet(
                        f"background-color: #1e1e1e; border: 2px solid #333333; "
                        f"border-radius: 12px; color: {color}; font-family: consolas, monospace; "
                        f"font-size: 44px; font-weight: bold;"
                    )

    def start_spin(self):
        if self.data["balance"] == 0:
            self.status_label.setText("Balance is $0. Click Deposit to add funds!")
            self.status_label.setStyleSheet("color: #ffbe0b;")
            return
        
        if self.is_spinning:
            return

        lines = self.lines_input.value()
        bet = self.bet_input.value()
        total_bet = bet * lines

        if total_bet > self.data["balance"]:
            self.status_label.setText(f"Not enough balance! Need ${total_bet}.")
            self.status_label.setStyleSheet("color: #ff4d4d;")
            return

        self.is_spinning = True
        self.spin_ticks = 0
        self.spin_btn.setEnabled(False)
        self.deposit_btn.setEnabled(False)
        self.lines_input.setEnabled(False)
        self.bet_input.setEnabled(False)

        self.status_label.setText("Spinning...")
        self.status_label.setStyleSheet("color: #f3fa05;")
        self.spin_timer.start(75)

    def animate_reels(self):
        self.spin_ticks += 1
        fake_columns = machine_spin()
        self.display_board(fake_columns)

        if self.spin_ticks >= self.max_ticks:
            self.spin_timer.stop()
            self.finish_spin()

    def finish_spin(self):
        lines = self.lines_input.value()
        bet = self.bet_input.value()
        total_bet = bet * lines

        slots = machine_spin()
        winnings, winning_lines = check_winnings(slots, lines, bet)

        self.display_board(slots, winning_lines)

        # update balance & stats
        self.data["balance"] += winnings - total_bet
        self.data["total_spins"] += 1
        if winnings > 0:
            self.data["total_wins"] += 1
            if winnings > self.data["biggest_win"]:
                self.data["biggest_win"] = winnings
            line_nums = ", ".join([str(l + 1) for l in winning_lines])
            self.status_label.setText(f"You won ${winnings} on line(s): {line_nums}!")
            self.status_label.setStyleSheet("color: #00ff41;")
        else:
            self.status_label.setText(f"No win. Lost ${total_bet}.")
            self.status_label.setStyleSheet("color: #cccccc;")

        self.balance_label.setText(f"Balance: ${self.data['balance']}")
        save_data(self.data)

        self.is_spinning = False
        self.spin_btn.setEnabled(True)
        self.deposit_btn.setEnabled(True)
        self.lines_input.setEnabled(True)
        self.bet_input.setEnabled(True)

    def add_funds(self):
        amount, ok = QInputDialog.getInt(self, "Deposit", "Enter deposit amount ($):", 50, 1, 10000)
        if ok:
            self.data["balance"] += amount
            self.balance_label.setText(f"Balance: ${self.data['balance']}")
            self.status_label.setText(f"Deposited ${amount}!")
            self.status_label.setStyleSheet("color: #00e5ff;")
            save_data(self.data)

    def show_stats(self):
        spins = self.data["total_spins"]
        wins = self.data["total_wins"]
        win_rate = (wins / spins * 100) if spins > 0 else 0
        biggest = self.data["biggest_win"]

        msg = (
            f"Total Spins: {spins}\n"
            f"Winning Spins: {wins}\n"
            f"Win Rate: {win_rate:.1f}%\n"
            f"Biggest Win: ${biggest}"
        )
        QMessageBox.information(self, "Session Stats", msg)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SlotMachineApp()
    window.show()
    sys.exit(app.exec_())