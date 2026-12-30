import sqlite3
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "finance.db"
JSON_PATH = BASE_DIR / "expenses.json"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                type TEXT NOT NULL
                    CHECK(type IN ('Income', 'Expense')),
                amount REAL NOT NULL
                    CHECK(amount > 0),
                category TEXT NOT NULL,
                description TEXT DEFAULT '',
                fingerprint TEXT UNIQUE
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                month TEXT PRIMARY KEY,
                amount REAL NOT NULL CHECK(amount >= 0)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)


def add_transaction(
    date,
    transaction_type,
    amount,
    category,
    description="",
    fingerprint=None
):
    if transaction_type not in ("Income", "Expense"):
        raise ValueError("Invalid transaction type")

    if float(amount) <= 0:
        raise ValueError("Amount must be greater than zero")

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO transactions
            (date, type, amount, category, description, fingerprint)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            date,
            transaction_type,
            float(amount),
            category,
            description,
            fingerprint
        ))

        return cursor.rowcount


def get_transactions():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT id, date, type, amount, category, description
            FROM transactions
            ORDER BY id DESC
        """).fetchall()

    return [dict(row) for row in rows]


def delete_transaction(transaction_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM transactions WHERE id = ?",
            (transaction_id,)
        )


def clear_transactions():
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions")


def get_financial_summary():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT
                COALESCE(SUM(
                    CASE WHEN type = 'Income'
                    THEN amount ELSE 0 END
                ), 0) AS income,

                COALESCE(SUM(
                    CASE WHEN type = 'Expense'
                    THEN amount ELSE 0 END
                ), 0) AS expense,

                COUNT(*) AS transactions
            FROM transactions
        """).fetchone()

    return dict(row)


def get_category_summary():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT category, SUM(amount) AS total
            FROM transactions
            WHERE type = 'Expense'
            GROUP BY category
            ORDER BY total DESC
        """).fetchall()

    return [dict(row) for row in rows]


def get_monthly_summary():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                SUBSTR(date, 1, 7) AS month,
                type,
                SUM(amount) AS total
            FROM transactions
            WHERE date IS NOT NULL
              AND date != ''
            GROUP BY SUBSTR(date, 1, 7), type
            ORDER BY month
        """).fetchall()

    return [dict(row) for row in rows]


def set_budget(month, amount):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO budgets (month, amount)
            VALUES (?, ?)
            ON CONFLICT(month)
            DO UPDATE SET amount = excluded.amount
        """, (month, float(amount)))


def get_budget(month):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT amount FROM budgets WHERE month = ?",
            (month,)
        ).fetchone()

    return float(row["amount"]) if row else 10000.0


def migrate_json_once():
    """
    Import old expenses.json records once.
    The original JSON file remains unchanged.
    """
    if not JSON_PATH.exists():
        return 0

    with get_connection() as conn:
        done = conn.execute("""
            SELECT value FROM settings
            WHERE key = 'json_migrated'
        """).fetchone()

        if done:
            return 0

    try:
        with open(JSON_PATH, "r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            return 0

    except (OSError, json.JSONDecodeError):
        return 0

    imported = 0

    for index, record in enumerate(records):
        try:
            amount = float(record.get("amount", 0))

            if amount <= 0:
                continue

            transaction_type = record.get("type", "Expense")

            if transaction_type not in ("Income", "Expense"):
                transaction_type = "Expense"

            result = add_transaction(
                date=record.get("date"),
                transaction_type=transaction_type,
                amount=amount,
                category=str(record.get("category", "Other")),
                description=str(record.get("description", "")),
                fingerprint=f"legacy-json-{index}"
            )

            imported += result

        except (ValueError, TypeError):
            continue

    with get_connection() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO settings (key, value)
            VALUES ('json_migrated', 'yes')
        """)

    return imported


def initialise_database():
    create_database()
    return migrate_json_once()


if __name__ == "__main__":
    create_database()
    print("SQLite database created successfully!")