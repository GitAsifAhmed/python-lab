import sqlite3
import os
import pandas as pd

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "finance.db")


def get_connection():
    return sqlite3.connect(DB_FILE)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                account TEXT DEFAULT 'Cash',
                description TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                category TEXT PRIMARY KEY,
                monthly_limit REAL NOT NULL
            )
        """)


def add_transaction(date, amount, t_type, category, account, description=""):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO transactions (date, amount, type, category, account, description)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (date, amount, t_type, category, account, description),
        )


def get_transactions(t_type=None, category=None, search=""):
    query = "SELECT * FROM transactions WHERE 1=1"
    params = []

    if t_type and t_type != "All":
        query += " AND type = ?"
        params.append(t_type)
    if category and category != "All":
        query += " AND category = ?"
        params.append(category)
    if search:
        query += " AND (description LIKE ? OR category LIKE ? OR account LIKE ?)"
        term = f"%{search}%"
        params.extend([term, term, term])

    query += " ORDER BY date DESC, id DESC"

    with get_connection() as conn:
        return pd.read_sql_query(query, conn, params=params)


def delete_transaction(transaction_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))


def set_budget(category, monthly_limit):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO budgets (category, monthly_limit)
            VALUES (?, ?)
            ON CONFLICT(category) DO UPDATE SET monthly_limit = excluded.monthly_limit
            """,
            (category, monthly_limit),
        )


def get_budgets():
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM budgets", conn)