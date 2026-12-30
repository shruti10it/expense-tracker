import streamlit as st

from sqlalchemy import text
from decimal import Decimal


# =====================================
# DATABASE CONNECTION
# =====================================

def get_engine():

    connection = st.connection(
        "postgresql",
        type="sql"
    )

    return connection.engine


# =====================================
# CREATE DATABASE TABLES
# =====================================

def initialise_database():

    engine = get_engine()

    with engine.begin() as conn:

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS transactions (

                id BIGINT GENERATED ALWAYS AS IDENTITY
                    PRIMARY KEY,

                owner_id TEXT NOT NULL,

                date DATE NOT NULL,

                type TEXT NOT NULL
                    CHECK(type IN ('Income', 'Expense')),

                amount NUMERIC(14,2) NOT NULL
                    CHECK(amount > 0),

                category TEXT NOT NULL,

                description TEXT NOT NULL DEFAULT '',

                fingerprint TEXT,

                UNIQUE(owner_id, fingerprint)
            )
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS budgets (

                owner_id TEXT NOT NULL,

                month TEXT NOT NULL,

                amount NUMERIC(14,2) NOT NULL
                    CHECK(amount >= 0),

                PRIMARY KEY(owner_id, month)
            )
        """))

        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS
            transactions_owner_date_idx
            ON transactions(owner_id, date)
        """))


# =====================================
# ADD TRANSACTION
# =====================================

def add_transaction(
    user_id,
    date,
    transaction_type,
    amount,
    category,
    description="",
    fingerprint=None
):

    if transaction_type not in (
        "Income",
        "Expense"
    ):

        raise ValueError(
            "Invalid transaction type"
        )

    amount = Decimal(str(amount))

    if amount <= 0:

        raise ValueError(
            "Amount must be greater than zero"
        )

    engine = get_engine()

    with engine.begin() as conn:

        result = conn.execute(
            text("""
                INSERT INTO transactions
                (
                    owner_id,
                    date,
                    type,
                    amount,
                    category,
                    description,
                    fingerprint
                )

                VALUES
                (
                    :user_id,
                    :date,
                    :type,
                    :amount,
                    :category,
                    :description,
                    :fingerprint
                )

                ON CONFLICT(owner_id, fingerprint)
                DO NOTHING

                RETURNING id
            """),
            {
                "user_id": user_id,
                "date": date,
                "type": transaction_type,
                "amount": amount,
                "category": category,
                "description": description,
                "fingerprint": fingerprint
            }
        )

        return result.scalar() is not None


# =====================================
# GET USER TRANSACTIONS
# =====================================

def get_transactions(user_id):

    engine = get_engine()

    with engine.connect() as conn:

        rows = conn.execute(
            text("""
                SELECT
                    id,
                    date,
                    type,
                    amount,
                    category,
                    description

                FROM transactions

                WHERE owner_id = :user_id

                ORDER BY id DESC
            """),
            {
                "user_id": user_id
            }
        ).mappings()

        return [
            dict(row)
            for row in rows
        ]


# =====================================
# DELETE TRANSACTION
# =====================================

def delete_transaction(
    user_id,
    transaction_id
):

    engine = get_engine()

    with engine.begin() as conn:

        result = conn.execute(
            text("""
                DELETE FROM transactions

                WHERE id = :transaction_id
                AND owner_id = :user_id
            """),
            {
                "transaction_id": transaction_id,
                "user_id": user_id
            }
        )

        return result.rowcount


# =====================================
# CLEAR USER TRANSACTIONS
# =====================================

def clear_transactions(user_id):

    engine = get_engine()

    with engine.begin() as conn:

        conn.execute(
            text("""
                DELETE FROM transactions

                WHERE owner_id = :user_id
            """),
            {
                "user_id": user_id
            }
        )


# =====================================
# FINANCIAL SUMMARY
# =====================================

def get_financial_summary(user_id):

    engine = get_engine()

    with engine.connect() as conn:

        row = conn.execute(
            text("""
                SELECT

                    COALESCE(
                        SUM(
                            CASE
                                WHEN type = 'Income'
                                THEN amount
                                ELSE 0
                            END
                        ),
                        0
                    ) AS income,

                    COALESCE(
                        SUM(
                            CASE
                                WHEN type = 'Expense'
                                THEN amount
                                ELSE 0
                            END
                        ),
                        0
                    ) AS expense,

                    COUNT(*) AS transactions

                FROM transactions

                WHERE owner_id = :user_id
            """),
            {
                "user_id": user_id
            }
        ).mappings().one()

        return dict(row)


# =====================================
# CATEGORY SUMMARY
# =====================================

def get_category_summary(user_id):

    engine = get_engine()

    with engine.connect() as conn:

        rows = conn.execute(
            text("""
                SELECT
                    category,
                    SUM(amount) AS total

                FROM transactions

                WHERE owner_id = :user_id
                AND type = 'Expense'

                GROUP BY category

                ORDER BY total DESC
            """),
            {
                "user_id": user_id
            }
        ).mappings()

        return [
            dict(row)
            for row in rows
        ]


# =====================================
# MONTHLY SUMMARY
# =====================================

def get_monthly_summary(user_id):

    engine = get_engine()

    with engine.connect() as conn:

        rows = conn.execute(
            text("""
                SELECT

                    TO_CHAR(
                        date,
                        'YYYY-MM'
                    ) AS month,

                    type,

                    SUM(amount) AS total

                FROM transactions

                WHERE owner_id = :user_id

                GROUP BY
                    TO_CHAR(date, 'YYYY-MM'),
                    type

                ORDER BY month
            """),
            {
                "user_id": user_id
            }
        ).mappings()

        return [
            dict(row)
            for row in rows
        ]


# =====================================
# SAVE MONTHLY BUDGET
# =====================================

def set_budget(
    user_id,
    month,
    amount
):

    amount = Decimal(str(amount))

    if amount < 0:

        raise ValueError(
            "Budget cannot be negative"
        )

    engine = get_engine()

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO budgets
                (
                    owner_id,
                    month,
                    amount
                )

                VALUES
                (
                    :user_id,
                    :month,
                    :amount
                )

                ON CONFLICT(owner_id, month)

                DO UPDATE SET
                    amount = excluded.amount
            """),
            {
                "user_id": user_id,
                "month": month,
                "amount": amount
            }
        )


# =====================================
# GET MONTHLY BUDGET
# =====================================

def get_budget(
    user_id,
    month
):

    engine = get_engine()

    with engine.connect() as conn:

        amount = conn.execute(
            text("""
                SELECT amount

                FROM budgets

                WHERE owner_id = :user_id
                AND month = :month
            """),
            {
                "user_id": user_id,
                "month": month
            }
        ).scalar()

        if amount is None:

            return 10000.0

        return float(amount)
