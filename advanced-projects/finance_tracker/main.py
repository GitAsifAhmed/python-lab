import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QComboBox, QDoubleSpinBox,
    QDateEdit, QTableWidget, QTableWidgetItem, QHeaderView,
    QProgressBar, QMessageBox, QFormLayout, QGroupBox, QScrollArea
)
from PyQt5.QtCore import Qt, QDate

import database
import analytics
from charts import FinanceChart

INCOME_CATEGORIES = ["Salary", "Freelance", "Business", "Gift", "Other"]
EXPENSE_CATEGORIES = ["Food", "Rent", "Transport", "Bills", "Shopping", "Health", "Other"]
ACCOUNTS = ["Cash", "Bank", "bKash", "Nagad", "Card"]


class FinanceManagerApp(QWidget):
    def __init__(self):
        super().__init__()
        database.init_db()
        self.initUI()
        self.refresh_all()

    def initUI(self):
        self.setWindowTitle("Personal Finance Manager")
        self.setMinimumSize(960, 660)

        main_layout = QVBoxLayout(self)
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)

        self.dashboard_tab = QWidget()
        self.transactions_tab = QWidget()
        self.budgets_tab = QWidget()

        self.tabs.addTab(self.dashboard_tab, "Dashboard")
        self.tabs.addTab(self.transactions_tab, "Transactions")
        self.tabs.addTab(self.budgets_tab, "Budgets")

        self.build_dashboard_tab()
        self.build_transactions_tab()
        self.build_budgets_tab()

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
                font-family: calibri;
                font-size: 15px;
            }
            QTabWidget::pane {
                border: 1px solid #333333;
                background-color: #121212;
            }
            QTabBar::tab {
                background-color: #1e1e1e;
                color: #cccccc;
                padding: 10px 24px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                margin-right: 4px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: #0d47a1;
                color: white;
            }
            QGroupBox {
                border: 1px solid #333333;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QLabel#kpiTitle {
                font-size: 13px;
                color: #aaaaaa;
            }
            QLabel#kpiValue {
                font-size: 24px;
                font-weight: bold;
            }
            QLineEdit, QComboBox, QDoubleSpinBox, QDateEdit {
                background-color: #1e1e1e;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 6px 8px;
                color: white;
            }
            QPushButton {
                background-color: #2c2c2c;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3d3d3d;
            }
            QPushButton#addBtn {
                background-color: #1b5e20;
            }
            QPushButton#addBtn:hover {
                background-color: #2e7d32;
            }
            QPushButton#deleteBtn {
                background-color: #b71c1c;
            }
            QPushButton#deleteBtn:hover {
                background-color: #c62828;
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

    def make_kpi_card(self, title, color):
        card = QGroupBox()
        layout = QVBoxLayout(card)
        lbl_title = QLabel(title)
        lbl_title.setObjectName("kpiTitle")
        lbl_title.setAlignment(Qt.AlignCenter)

        lbl_val = QLabel("$0.00")
        lbl_val.setObjectName("kpiValue")
        lbl_val.setAlignment(Qt.AlignCenter)
        lbl_val.setStyleSheet(f"color: {color};")

        layout.addWidget(lbl_title)
        layout.addWidget(lbl_val)
        return card, lbl_val

    def build_dashboard_tab(self):
        layout = QVBoxLayout(self.dashboard_tab)

        # KPI Cards Row
        kpi_row = QHBoxLayout()
        inc_card, self.lbl_income = self.make_kpi_card("TOTAL INCOME", "#00ff41")
        exp_card, self.lbl_expense = self.make_kpi_card("TOTAL EXPENSE", "#ff4d4d")
        net_card, self.lbl_net = self.make_kpi_card("NET SAVINGS", "#00e5ff")
        rate_card, self.lbl_rate = self.make_kpi_card("SAVINGS RATE", "#ffbe0b")

        for card in (inc_card, exp_card, net_card, rate_card):
            kpi_row.addWidget(card)

        layout.addLayout(kpi_row)

        # Embedded Matplotlib Dashboard
        self.chart = FinanceChart(self)
        layout.addWidget(self.chart)

    def build_transactions_tab(self):
        layout = QVBoxLayout(self.transactions_tab)

        # Add Transaction Form
        form_box = QGroupBox("Add New Transaction")
        form_layout = QHBoxLayout(form_box)

        self.date_input = QDateEdit(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("yyyy-MM-dd")

        self.type_input = QComboBox()
        self.type_input.addItems(["Expense", "Income"])
        self.type_input.currentTextChanged.connect(self.update_category_dropdown)

        self.cat_input = QComboBox()
        self.cat_input.addItems(EXPENSE_CATEGORIES)

        self.acc_input = QComboBox()
        self.acc_input.addItems(ACCOUNTS)

        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0.01, 10000000.0)
        self.amount_input.setDecimals(2)
        self.amount_input.setPrefix("$")

        self.desc_input = QLineEdit()
        self.desc_input.setPlaceholderText("Description (optional)")

        self.add_btn = QPushButton("Add")
        self.add_btn.setObjectName("addBtn")
        self.add_btn.clicked.connect(self.handle_add_transaction)

        form_layout.addWidget(self.date_input)
        form_layout.addWidget(self.type_input)
        form_layout.addWidget(self.cat_input)
        form_layout.addWidget(self.acc_input)
        form_layout.addWidget(self.amount_input)
        form_layout.addWidget(self.desc_input, 2)
        form_layout.addWidget(self.add_btn)
        layout.addWidget(form_box)

        # Search & Filter Row
        filter_row = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search description, category, or account...")
        self.search_input.textChanged.connect(self.refresh_table)

        self.filter_type = QComboBox()
        self.filter_type.addItems(["All", "Income", "Expense"])
        self.filter_type.currentTextChanged.connect(self.refresh_table)

        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.setObjectName("deleteBtn")
        self.delete_btn.clicked.connect(self.handle_delete_transaction)

        filter_row.addWidget(self.search_input, 2)
        filter_row.addWidget(QLabel("Type:"))
        filter_row.addWidget(self.filter_type)
        filter_row.addWidget(self.delete_btn)
        layout.addLayout(filter_row)

        # Transactions Table
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Date", "Type", "Category", "Account", "Amount", "Description"]
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.table)

    def build_budgets_tab(self):
        layout = QVBoxLayout(self.budgets_tab)

        # Set Budget Form
        budget_box = QGroupBox("Set Monthly Category Limit")
        form_layout = QHBoxLayout(budget_box)

        self.budget_cat_input = QComboBox()
        self.budget_cat_input.addItems(EXPENSE_CATEGORIES)

        self.budget_limit_input = QDoubleSpinBox()
        self.budget_limit_input.setRange(1.0, 10000000.0)
        self.budget_limit_input.setDecimals(2)
        self.budget_limit_input.setPrefix("$")
        self.budget_limit_input.setValue(200.0)

        save_budget_btn = QPushButton("Save Budget")
        save_budget_btn.setObjectName("addBtn")
        save_budget_btn.clicked.connect(self.handle_save_budget)

        form_layout.addWidget(QLabel("Category:"))
        form_layout.addWidget(self.budget_cat_input)
        form_layout.addWidget(QLabel("Limit:"))
        form_layout.addWidget(self.budget_limit_input)
        form_layout.addWidget(save_budget_btn)
        form_layout.addStretch()
        layout.addWidget(budget_box)

        # Scrollable Budget Progress Bars
        self.budget_container = QWidget()
        self.budget_list_layout = QVBoxLayout(self.budget_container)
        self.budget_list_layout.setAlignment(Qt.AlignTop)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.budget_container)
        layout.addWidget(scroll)

    def update_category_dropdown(self, t_type):
        self.cat_input.clear()
        if t_type == "Income":
            self.cat_input.addItems(INCOME_CATEGORIES)
        else:
            self.cat_input.addItems(EXPENSE_CATEGORIES)

    def handle_add_transaction(self):
        date = self.date_input.date().toString("yyyy-MM-dd")
        t_type = self.type_input.currentText()
        category = self.cat_input.currentText()
        account = self.acc_input.currentText()
        amount = self.amount_input.value()
        description = self.desc_input.text().strip()

        database.add_transaction(date, amount, t_type, category, account, description)
        self.desc_input.clear()
        self.refresh_all()

    def handle_delete_transaction(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "No Selection", "Please select a transaction to delete.")
            return

        tx_id = int(self.table.item(selected_row, 0).text())
        confirm = QMessageBox.question(
            self, "Confirm Delete", f"Delete transaction #{tx_id}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            database.delete_transaction(tx_id)
            self.refresh_all()

    def handle_save_budget(self):
        cat = self.budget_cat_input.currentText()
        limit = self.budget_limit_input.value()
        database.set_budget(cat, limit)
        self.refresh_budgets()

    def refresh_table(self):
        df = database.get_transactions(
            t_type=self.filter_type.currentText(),
            search=self.search_input.text().strip()
        )
        self.table.setRowCount(len(df))
        for row_idx, row in df.iterrows():
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(row["id"])))
            self.table.setItem(row_idx, 1, QTableWidgetItem(str(row["date"])))
            self.table.setItem(row_idx, 2, QTableWidgetItem(str(row["type"])))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(row["category"])))
            self.table.setItem(row_idx, 4, QTableWidgetItem(str(row["account"])))
            self.table.setItem(row_idx, 5, QTableWidgetItem(f"${row['amount']:.2f}"))
            self.table.setItem(row_idx, 6, QTableWidgetItem(str(row["description"])))

    def refresh_budgets(self):
        while self.budget_list_layout.count():
            child = self.budget_list_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        df = database.get_transactions()
        budgets_df = database.get_budgets()

        if budgets_df.empty:
            empty_lbl = QLabel("No budgets set yet. Add a category limit above.")
            empty_lbl.setStyleSheet("color: #888888; padding: 12px;")
            self.budget_list_layout.addWidget(empty_lbl)
            return

        for item in analytics.check_budget_status(df, budgets_df):
            group = QGroupBox(f"{item['category']} — ${item['spent']:.2f} / ${item['limit']:.2f}")
            g_layout = QVBoxLayout(group)

            bar = QProgressBar()
            bar.setValue(item["percent"])
            bar.setFormat(f"{item['raw_percent']:.1f}% used")

            bar_color = "#b71c1c" if item["over_budget"] else "#1b5e20"
            if not item["over_budget"] and item["raw_percent"] >= 80:
                bar_color = "#f9a825"

            bar.setStyleSheet(
                f"QProgressBar::chunk {{ background-color: {bar_color}; border-radius: 5px; }}"
            )
            g_layout.addWidget(bar)
            self.budget_list_layout.addWidget(group)

    def refresh_all(self):
        df = database.get_transactions()
        summary = analytics.get_summary(df)

        self.lbl_income.setText(f"${summary['income']:.2f}")
        self.lbl_expense.setText(f"${summary['expense']:.2f}")
        self.lbl_net.setText(f"${summary['net']:.2f}")
        self.lbl_rate.setText(f"{summary['savings_rate']:.1f}%")

        self.chart.update_charts(df)
        self.refresh_table()
        self.refresh_budgets()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FinanceManagerApp()
    window.show()
    sys.exit(app.exec_())