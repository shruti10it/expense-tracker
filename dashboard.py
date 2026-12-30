import streamlit as st
import pandas as pd
import plotly.express as px
import hashlib
import logging

from datetime import date
from io import BytesIO

from database import (
    initialise_database,
    add_transaction,
    get_transactions,
    delete_transaction,
    clear_transactions,
    get_financial_summary,
    get_category_summary,
    get_monthly_summary,
    set_budget,
    get_budget
)


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Personal Finance Analytics Pro",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Finance Analytics Dashboard")

st.caption(
    "Python | PostgreSQL | Pandas | Excel | Plotly | Streamlit"
)


# =====================================
# GOOGLE AUTHENTICATION
# =====================================

if not st.user.is_logged_in:

    st.subheader("🔐 Welcome to Personal Finance Analytics")

    st.info(
        "Login with Google to securely manage "
        "your income, expenses, savings and budgets."
    )

    st.button(
        "🔐 Login with Google",
        on_click=st.login
    )

    st.stop()


# =====================================
# USER IDENTITY
# =====================================

issuer = st.user.get("iss")
subject = st.user.get("sub")

if not issuer or not subject:

    st.error(
        "Unable to verify your Google identity."
    )

    st.stop()

user_id = f"{issuer}|{subject}"


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.header("👤 My Account")

    username = (
        st.user.get("name")
        or st.user.get("email")
        or "User"
    )

    st.success(f"Welcome, {username}!")

    st.write("Your personal finance dashboard")

    st.divider()

    st.button(
        "🚪 Logout",
        on_click=st.logout
    )


# =====================================
# DATABASE INITIALISATION
# =====================================

logger = logging.getLogger(__name__)

try:

    initialise_database()

    records = get_transactions(user_id)

except Exception as error:

    logger.error(
        "Database initialisation failed. Error type: %s",
        type(error).__name__
    )

    st.error(
        "Database connection failed."
    )

    st.warning(
        "The database could not be initialised. "
        "Please check the PostgreSQL configuration."
    )

    st.info(
        f"Error Type: {type(error).__name__}"
    )

    st.stop()


st.info(
    "Track income, expenses, savings, budgets "
    "and monthly financial trends."
)


# =====================================
# DATA PROCESSING
# =====================================

df = pd.DataFrame(
    records,
    columns=[
        "id",
        "date",
        "type",
        "amount",
        "category",
        "description"
    ]
)

df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)


# =====================================
# ADD TRANSACTION
# =====================================

st.header("➕ Add New Transaction")

with st.form(
    "add_transaction_form",
    clear_on_submit=True
):

    col1, col2 = st.columns(2)

    with col1:

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Expense", "Income"]
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=100.0
        )

    with col2:

        transaction_date = st.date_input(
            "Transaction Date",
            value=date.today()
        )

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Healthcare",
                "Education",
                "Entertainment",
                "Salary",
                "Freelance",
                "Business",
                "Investment",
                "Other"
            ]
        )

    description = st.text_input(
        "Description",
        max_chars=500
    )

    submitted = st.form_submit_button(
        "Add Transaction"
    )


if submitted:

    if amount <= 0:

        st.warning(
            "Enter an amount greater than zero."
        )

    else:

        add_transaction(
            user_id,
            transaction_date,
            transaction_type,
            amount,
            category,
            description
        )

        st.success(
            "Transaction added successfully!"
        )

        st.rerun()


# =====================================
# EXCEL / CSV UPLOAD
# =====================================

st.divider()

st.header("📁 Upload Excel / CSV Dataset")

uploaded_file = st.file_uploader(
    "Upload Financial Dataset",
    type=["xlsx", "csv"]
)

st.caption(
    "Required columns: date, type, amount, "
    "category, description"
)


if uploaded_file is not None:

    try:

        if uploaded_file.name.lower().endswith(".csv"):

            uploaded_df = pd.read_csv(
                uploaded_file
            )

        else:

            uploaded_df = pd.read_excel(
                uploaded_file
            )

        uploaded_df.columns = (
            uploaded_df.columns
            .astype(str)
            .str.strip()
            .str.lower()
        )

        required = [
            "date",
            "type",
            "amount",
            "category",
            "description"
        ]

        missing = [
            column
            for column in required
            if column not in uploaded_df.columns
        ]

        if missing:

            st.error(
                "Missing columns: "
                + ", ".join(missing)
            )

        else:

            uploaded_df = uploaded_df[
                required
            ].copy()

            uploaded_df["date"] = pd.to_datetime(
                uploaded_df["date"],
                errors="coerce",
                dayfirst=True
            )

            uploaded_df["amount"] = pd.to_numeric(
                uploaded_df["amount"],
                errors="coerce"
            )

            uploaded_df["type"] = (
                uploaded_df["type"]
                .astype(str)
                .str.strip()
                .str.title()
            )

            uploaded_df["category"] = (
                uploaded_df["category"]
                .fillna("Other")
                .astype(str)
                .str.strip()
                .str.title()
            )

            uploaded_df["description"] = (
                uploaded_df["description"]
                .fillna("")
                .astype(str)
                .str.strip()
            )

            original_count = len(
                uploaded_df
            )

            uploaded_df = uploaded_df.dropna(
                subset=["date", "amount"]
            )

            uploaded_df = uploaded_df[
                (uploaded_df["amount"] > 0)
                & uploaded_df["type"].isin(
                    ["Income", "Expense"]
                )
            ]

            rejected = (
                original_count
                - len(uploaded_df)
            )

            st.success(
                f"{len(uploaded_df)} valid "
                "transactions found."
            )

            if rejected:

                st.warning(
                    f"{rejected} invalid rows excluded."
                )

            st.dataframe(
                uploaded_df,
                use_container_width=True
            )

            if st.button(
                "Import Transactions"
            ):

                added = 0
                duplicates = 0

                for _, row in uploaded_df.iterrows():

                    transaction_date = (
                        row["date"].strftime(
                            "%Y-%m-%d"
                        )
                    )

                    values = [
                        transaction_date,
                        row["type"],
                        f"{float(row['amount']):.2f}",
                        row["category"].casefold(),
                        row["description"].casefold()
                    ]

                    fingerprint = hashlib.sha256(
                        "|".join(values).encode(
                            "utf-8"
                        )
                    ).hexdigest()

                    result = add_transaction(
                        user_id,
                        transaction_date,
                        row["type"],
                        float(row["amount"]),
                        row["category"],
                        row["description"],
                        fingerprint
                    )

                    if result:

                        added += 1

                    else:

                        duplicates += 1

                st.success(
                    f"{added} imported, "
                    f"{duplicates} duplicates skipped."
                )

                if added:

                    st.rerun()

    except Exception:

        st.error(
            "File processing failed. "
            "Please check your dataset format."
        )


# =====================================
# FINANCIAL OVERVIEW
# =====================================

st.divider()

st.header("📊 Financial Overview")

summary = get_financial_summary(
    user_id
)

income = float(
    summary["income"]
)

expense = float(
    summary["expense"]
)

savings = income - expense

savings_rate = (
    savings / income * 100
    if income > 0
    else None
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💵 Total Income",
    f"₹{income:,.2f}"
)

col2.metric(
    "💸 Total Expenses",
    f"₹{expense:,.2f}"
)

col3.metric(
    "💰 Net Savings",
    f"₹{savings:,.2f}"
)

col4.metric(
    "📈 Savings Rate",
    f"{savings_rate:.1f}%"
    if savings_rate is not None
    else "N/A"
)

st.metric(
    "Total Transactions",
    summary["transactions"]
)


# =====================================
# CATEGORY ANALYSIS
# =====================================

st.divider()

st.header(
    "📊 Category-wise Expense Analysis"
)

category_data = pd.DataFrame(
    get_category_summary(user_id)
)

if not category_data.empty:

    category_data["total"] = pd.to_numeric(
        category_data["total"]
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            category_data,
            x="category",
            y="total",
            color="category",
            title="Expenses by Category",
            labels={
                "total": "Amount (₹)",
                "category": "Category"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.pie(
            category_data,
            names="category",
            values="total",
            hole=0.45,
            title="Expense Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

else:

    st.info(
        "No expense data available."
    )


# =====================================
# MONTHLY ANALYSIS
# =====================================

st.divider()

st.header(
    "📅 Monthly Income vs Expense Analysis"
)

monthly_df = pd.DataFrame(
    get_monthly_summary(user_id)
)

if not monthly_df.empty:

    monthly_df["total"] = pd.to_numeric(
        monthly_df["total"]
    )

    fig = px.bar(
        monthly_df,
        x="month",
        y="total",
        color="type",
        barmode="group",
        title="Monthly Financial Trends",
        labels={
            "month": "Month",
            "total": "Amount (₹)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Add transactions to view monthly trends."
    )


# =====================================
# MONTHLY BUDGET
# =====================================

st.divider()

st.header("🎯 Monthly Budget Tracking")

current_month = date.today().strftime(
    "%Y-%m"
)

with st.form("budget_form"):

    budget = st.number_input(
        "Monthly Budget (₹)",
        min_value=0.0,
        value=float(
            get_budget(
                user_id,
                current_month
            )
        ),
        step=500.0
    )

    save_budget = st.form_submit_button(
        "Save Budget"
    )


if save_budget:

    set_budget(
        user_id,
        current_month,
        budget
    )

    st.success(
        "Budget saved successfully!"
    )


monthly_expense = 0.0

if not df.empty:

    current_df = df[
        (df["type"] == "Expense")
        & (
            df["date"].dt.strftime("%Y-%m")
            == current_month
        )
    ]

    monthly_expense = float(
        current_df["amount"].sum()
    )


st.metric(
    "Current Month Expenses",
    f"₹{monthly_expense:,.2f}"
)


if budget > 0:

    usage = monthly_expense / budget

    st.progress(
        min(float(usage), 1.0)
    )

    st.write(
        f"Budget Used: {usage * 100:.1f}%"
    )

    if usage > 1:

        st.error(
            "Monthly budget exceeded!"
        )

    elif usage >= 0.8:

        st.warning(
            "You have used at least "
            "80% of your monthly budget."
        )

    else:

        st.success(
            "Spending is within budget."
        )


# =====================================
# AUTOMATED SPENDING INSIGHTS
# =====================================

st.divider()

st.header("🧠 Automated Spending Insights")

if not category_data.empty and expense > 0:

    top = category_data.iloc[0]

    percentage = (
        float(top["total"])
        / expense * 100
    )

    st.info(
        f"Highest spending category: "
        f"{top['category']}"
    )

    st.info(
        f"{top['category']} contributes "
        f"{percentage:.1f}% of expenses."
    )

    expense_count = len(
        df[df["type"] == "Expense"]
    )

    if expense_count:

        average = (
            expense / expense_count
        )

        st.info(
            f"Average expense transaction: "
            f"₹{average:,.2f}"
        )

    if income > 0:

        st.info(
            f"Net savings: ₹{savings:,.2f}"
        )

else:

    st.info(
        "Add expenses to generate insights."
    )


# =====================================
# TRANSACTION HISTORY
# =====================================

st.divider()

st.header("📋 Transaction History")

if not df.empty:

    selected_type = st.selectbox(
        "Filter by Type",
        ["All", "Income", "Expense"]
    )

    categories = sorted(
        df["category"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_category = st.selectbox(
        "Filter by Category",
        ["All"] + categories
    )

    filtered = df.copy()

    if selected_type != "All":

        filtered = filtered[
            filtered["type"]
            == selected_type
        ]

    if selected_category != "All":

        filtered = filtered[
            filtered["category"]
            == selected_category
        ]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("📥 Download Reports")

    csv_data = filtered.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        "Download CSV Report",
        csv_data,
        "finance_report.csv",
        "text/csv"
    )

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        filtered.to_excel(
            writer,
            sheet_name="Transactions",
            index=False
        )

        if not category_data.empty:

            category_data.to_excel(
                writer,
                sheet_name="Category Analysis",
                index=False
            )

        if not monthly_df.empty:

            monthly_df.to_excel(
                writer,
                sheet_name="Monthly Analysis",
                index=False
            )

    st.download_button(
        "Download Excel Report",
        output.getvalue(),
        "finance_report.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

else:

    st.info(
        "No transactions found."
    )


# =====================================
# MANAGE TRANSACTIONS
# =====================================

st.divider()

st.header("🗑️ Manage Transactions")

if records:

    options = {
        (
            f"{record['id']} | "
            f"₹{float(record['amount']):,.2f} | "
            f"{record['category']} | "
            f"{record['description']}"
        ): record["id"]
        for record in records
    }

    selected = st.selectbox(
        "Select Transaction",
        list(options.keys())
    )

    if st.button(
        "Delete Selected Transaction"
    ):

        delete_transaction(
            user_id,
            options[selected]
        )

        st.success(
            "Transaction deleted!"
        )

        st.rerun()

    confirm = st.checkbox(
        "I understand that all my transactions "
        "will be permanently deleted."
    )

    if st.button(
        "Clear All My Transactions",
        disabled=not confirm
    ):

        clear_transactions(
            user_id
        )

        st.success(
            "All your transactions cleared!"
        )

        st.rerun()

else:

    st.info(
        "No transactions to manage."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Personal Finance Analytics Pro | "
    "Python • PostgreSQL • Pandas • "
    "Excel • Plotly • Streamlit"
)
