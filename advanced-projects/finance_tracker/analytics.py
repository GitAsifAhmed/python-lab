import pandas as pd


def get_summary(df):
    if df.empty:
        return {"income": 0.0, "expense": 0.0, "net": 0.0, "savings_rate": 0.0}

    income = df[df["type"] == "Income"]["amount"].sum()
    expense = df[df["type"] == "Expense"]["amount"].sum()
    net = income - expense
    savings_rate = (net / income * 100) if income > 0 else 0.0

    return {
        "income": income,
        "expense": expense,
        "net": net,
        "savings_rate": savings_rate,
    }


def get_expense_by_category(df):
    expenses = df[df["type"] == "Expense"]
    if expenses.empty:
        return pd.Series(dtype=float)
    return expenses.groupby("category")["amount"].sum().sort_values(ascending=False)


def check_budget_status(df, budgets_df):
    expenses_by_cat = get_expense_by_category(df)
    status = []

    for _, row in budgets_df.iterrows():
        cat = row["category"]
        limit = row["monthly_limit"]
        spent = expenses_by_cat.get(cat, 0.0)
        percent = (spent / limit * 100) if limit > 0 else 0.0
        status.append({
            "category": cat,
            "spent": spent,
            "limit": limit,
            "percent": min(int(percent), 100),
            "raw_percent": percent,
            "over_budget": spent > limit,
        })
    return status