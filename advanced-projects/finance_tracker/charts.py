import pandas as pd
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class FinanceChart(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(10, 4), facecolor="#121212")
        super().__init__(self.fig)
        self.setParent(parent)

    def update_charts(self, df):
        self.fig.clear()
        ax1 = self.fig.add_subplot(121, facecolor="#1a1a1a")
        ax2 = self.fig.add_subplot(122, facecolor="#1a1a1a")

        if df.empty:
            for ax in (ax1, ax2):
                ax.text(0.5, 0.5, "No transactions yet", color="#888888",
                        ha="center", va="center", fontsize=12)
                ax.axis("off")
            self.draw()
            return

        # Left chart: Income vs Expense over time
        plot_df = df.copy()
        plot_df["date"] = pd.to_datetime(plot_df["date"])
        plot_df.set_index("date", inplace=True)

        income_series = plot_df[plot_df["type"] == "Income"]["amount"].resample("D").sum()
        expense_series = plot_df[plot_df["type"] == "Expense"]["amount"].resample("D").sum()
        all_dates = income_series.index.union(expense_series.index)
        income_series = income_series.reindex(all_dates, fill_value=0)
        expense_series = expense_series.reindex(all_dates, fill_value=0)

        ax1.plot(income_series.index, income_series.values, label="Income", color="#00ff41", marker="o")
        ax1.plot(expense_series.index, expense_series.values, label="Expense", color="#ff4d4d", marker="o")
        ax1.set_title("Cash Flow Over Time", color="white", fontsize=12)
        ax1.tick_params(colors="#cccccc", labelsize=8)
        ax1.legend(facecolor="#1e1e1e", edgecolor="#333333", labelcolor="white")
        ax1.grid(True, color="#333333", linestyle="--", alpha=0.6)
        self.fig.autofmt_xdate()

        # Right chart: Expense breakdown by category
        cat_totals = plot_df[plot_df["type"] == "Expense"].groupby("category")["amount"].sum()
        if not cat_totals.empty:
            wedges, texts, autotexts = ax2.pie(
                cat_totals.values,
                labels=cat_totals.index,
                autopct="%1.1f%%",
                startangle=140,
                textprops={"color": "white", "fontsize": 9},
            )
            ax2.set_title("Expenses by Category", color="white", fontsize=12)
        else:
            ax2.text(0.5, 0.5, "No expenses logged", color="#888888",
                     ha="center", va="center", fontsize=11)
            ax2.axis("off")

        self.fig.tight_layout()
        self.draw()