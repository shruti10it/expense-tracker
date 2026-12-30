# 💰 Personal Finance Analytics Pro

### Interactive Financial Analytics Dashboard with Google Authentication & PostgreSQL

A Python-based personal finance analytics application designed to help users track income, expenses, savings, monthly budgets, and spending patterns through interactive visualisations.

The project combines **Data Analytics, SQL, Python, and Cloud Application Development** to transform financial transaction records into meaningful insights.

---

## 🌐 Live Project Demo

### 🚀 Personal Finance Analytics Pro (Multi-User Version)

🔗 https://shruti-finance-pro-test.streamlit.app/

**Features:** Google Authentication, PostgreSQL Database, User-Specific Financial Records, Interactive Analytics, and Financial Reporting.

**Access Note:** The application currently uses Google OAuth Testing Mode. Only authorised test users can sign in.

### 📊 Original Personal Finance Analytics Dashboard

🔗 [View Original Analytics Dashboard](https://expense-tracker-w6chnvbntc9g9bqcppb9it.streamlit.app/)

The original version demonstrates financial analytics using Python, SQLite, Pandas, Plotly, Excel, and Streamlit.

---

## 📌 Project Overview

Personal Finance Analytics Pro is an interactive financial data analytics application that helps users understand and monitor their financial activities.

The application enables users to:

- Track income and expenses
- Calculate savings and savings rates
- Analyse spending patterns
- Monitor monthly budgets
- Visualise financial trends
- Import Excel and CSV datasets
- Generate downloadable reports
- Access user-specific financial records

The project demonstrates an end-to-end workflow involving data collection, validation, SQL-based aggregation, financial analysis, visualisation, and dashboard deployment.

---

## 🎯 Project Objectives

1. Develop an interactive personal finance analytics dashboard.
2. Analyse income and expense transactions using Python and SQL.
3. Calculate key financial performance indicators.
4. Identify major spending categories.
5. Visualise monthly income and expense trends.
6. Monitor monthly budget utilisation.
7. Automate financial reporting.
8. Implement authenticated user-specific financial records.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application Logic and Financial Calculations |
| SQL | Data Queries and Aggregations |
| PostgreSQL | Multi-User Financial Data Storage |
| SQLite | Original Version Database |
| Pandas | Data Cleaning and Transformation |
| Plotly | Interactive Data Visualisation |
| Streamlit | Dashboard Development |
| Google OAuth / OIDC | User Authentication |
| Microsoft Excel | Data Import and Export |
| CSV | Dataset Import and Reporting |
| GitHub | Version Control |
| Streamlit Community Cloud | Application Deployment |
| Neon | Hosted PostgreSQL Database |

---

## ✨ Key Features

### 1. 💰 Income and Expense Tracking

Users can record financial transactions with:

- Transaction Date
- Transaction Type
- Amount
- Category
- Description

The application stores transactions in PostgreSQL and retrieves records associated with the authenticated user.

### 2. 📊 Financial KPI Dashboard

Automatically calculates:

- Total Income
- Total Expenses
- Net Savings
- Savings Rate
- Total Transactions

### 3. 📈 Interactive Financial Visualisations

Built using Plotly.

Includes:

- Category-wise Expense Bar Chart
- Expense Distribution Donut Chart
- Monthly Income vs Expense Comparison

These visualisations help users identify spending patterns and understand financial trends.

### 4. 📁 Excel and CSV Data Processing

Supports importing financial datasets from Excel and CSV files.

Data processing includes:

- Column Validation
- Date Conversion
- Numeric Data Conversion
- Invalid Record Filtering
- Transaction Type Standardisation
- Category Cleaning
- Duplicate Detection

### 5. 🎯 Monthly Budget Tracking

Users can set monthly spending budgets.

The dashboard provides:

- Monthly Expense Totals
- Budget Utilisation Percentage
- Budget Progress Indicator
- Spending Warnings

Budget warnings are displayed when spending reaches at least 80% of the configured monthly budget.

### 6. 🧠 Automated Financial Insights

Provides rule-based insights, including:

- Highest Spending Category
- Category Contribution Percentage
- Average Expense Transaction
- Net Savings

These insights are generated using financial calculations rather than a generative AI model.

### 7. 📥 Financial Reports

Users can download:

- CSV Transaction Reports
- Excel Transaction Reports
- Category Analysis
- Monthly Financial Analysis

### 8. 🔐 Google Authentication

The multi-user version uses Streamlit's OpenID Connect authentication integration.

Users sign in through Google before accessing their financial dashboard.

### 9. 🗄️ PostgreSQL Integration

The application uses a hosted PostgreSQL database to store:

- Income Transactions
- Expense Transactions
- Monthly Budgets
- User-Associated Financial Records

Database queries filter records using the authenticated user's identity.

---

## 📊 Financial KPI Calculations

### Net Savings

Net Savings = Total Income - Total Expenses

### Savings Rate

Savings Rate (%) = (Net Savings / Total Income) × 100

Calculated when total income is greater than zero.

### Budget Utilisation

Budget Utilisation (%) = (Monthly Expenses / Monthly Budget) × 100

Calculated when the monthly budget is greater than zero.

### Category Contribution

Category Contribution (%) = (Category Expenses / Total Expenses) × 100

These metrics provide a quantitative overview of financial performance.

---

## 🔄 Application Workflow

1. User signs in using Google authentication.
2. Streamlit identifies the authenticated user.
3. The user adds or imports financial transactions.
4. PostgreSQL stores the user-associated records.
5. SQL queries calculate financial summaries.
6. Pandas processes transaction data.
7. Plotly generates interactive charts.
8. Streamlit displays financial KPIs and insights.
9. Users can export financial reports.

---

## 🧪 Functional Testing

The following functionality has been tested:

- Google Login and Logout
- PostgreSQL Database Connectivity
- Adding a Sample Expense Transaction
- Retrieving Saved Financial Records
- Basic User-Specific Data Separation

### Multi-User Test

Two Google accounts were used during initial testing.

**Test Account 1:**
- One sample expense transaction
- Total Expenses: ₹100
- Total Transactions: 1

**Test Account 2:**
- Total Transactions: 0
- First account's sample expense was not visible

Returning to the first account showed its previously saved transaction.

This confirms basic application-level user-specific data handling.

It does not constitute a complete production security audit.

---

## 🔒 Security Considerations

- Google authentication is required to access the multi-user dashboard.
- Database queries filter records by authenticated user identity.
- Application credentials are stored in Streamlit Secrets.
- Sensitive credentials are excluded from GitHub using `.gitignore`.

Before production use, additional security testing, database access-control review, backup planning, and privacy safeguards are required.

---

## 📸 Dashboard Screenshots

### Financial Dashboard

dashboard.jpeg

### Expense Analysis

expenses%20chart.jpeg

### Transaction Management

manage%20expenses.jpeg

*Screenshots illustrate the original analytics dashboard.*

---

## 🚀 Future Enhancements

Potential improvements include:

- Advanced SQL Analytics
- Month-over-Month Spending Analysis
- Financial Forecasting
- Savings Goal Tracking
- AI-Assisted Spending Recommendations
- Multi-Currency Support
- Mobile UI Improvements
- Power BI Financial Reporting

These are planned enhancements and are not claimed as implemented features.

---

## 💼 Skills Demonstrated

### Data Analytics

- Data Cleaning
- Data Transformation
- SQL Aggregations
- Financial KPI Analysis
- Exploratory Data Analysis
- Interactive Data Visualisation
- Financial Reporting

### Application Development

- Python Programming
- Streamlit Dashboard Development
- PostgreSQL Integration
- Google Authentication
- GitHub Version Control
- Cloud Deployment

---

## 👩‍💻 Developer

**Shruti**

Python | SQL | Pandas | Excel | Plotly | Streamlit | Data Analytics

### GitHub Profile

https://github.com/shruti10it

### Project Repository

https://github.com/shruti10it/expense-tracker

---

## 📌 Project Status

**Functional Prototype | Deployed | Testing and Refinement**

The project demonstrates financial analytics, authenticated user access, PostgreSQL integration, and interactive dashboard development.

The multi-user application is currently in testing mode and has not undergone a complete production security audit.

---

⭐ If you find this project useful, consider starring the repository.
