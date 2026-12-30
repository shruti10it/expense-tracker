# 💰 Personal Finance Analytics Dashboard

An interactive personal finance analytics application built using Python, SQLite, Pandas, Excel, Plotly and Streamlit.

## 📌 Project Overview

This project helps users track income, expenses, savings and monthly budgets through interactive financial dashboards.

It combines data processing, SQL-based analysis and data visualisation to provide insights into personal spending patterns.

## 🛠️ Tech Stack

- Python
- SQLite / SQL
- Pandas
- Microsoft Excel
- Plotly
- Streamlit
- Git & GitHub

## ✨ Features

- Income and expense tracking
- Excel and CSV data upload
- Data validation and cleaning
- Duplicate detection for imported transactions
- SQLite transaction storage
- Financial KPI dashboard
- Category-wise expense analysis
- Monthly income vs expense analysis
- Budget tracking
- Automated spending insights
- Transaction filtering
- Excel and CSV report downloads
- Transaction deletion and management

## 📊 Key Performance Indicators

The dashboard calculates:

- Total Income
- Total Expenses
- Net Savings
- Savings Rate
- Total Transactions
- Monthly Budget Utilisation

## 📂 Project Structure

```text
EXPENSE TRACKER/
├── dashboard.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

1. Clone the repository.

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Initialise the SQLite database:

```bash
python database.py
```

4. Run the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

## 📁 Excel / CSV Dataset Format

Required columns:

- date
- type
- amount
- category
- description

Supported transaction types:

- Income
- Expense

## 🔍 Data Analytics Workflow

Excel / CSV Dataset
→ Data Validation
→ Pandas Processing
→ SQLite Database
→ SQL Aggregation
→ Interactive Dashboard
→ Financial Insights
→ Downloadable Reports

## 📈 Business Insights

The application helps users:

- Identify their highest spending categories.
- Compare monthly income and expenses.
- Monitor savings performance.
- Track budget utilisation.
- Understand spending patterns.

## ⚠️ Storage Limitation

The current application uses a local SQLite database.

Local SQLite storage is suitable for development and demonstration, but data persistence is not guaranteed when deployed on Streamlit Community Cloud.

For production use, a persistent external database is recommended.

## 🚀 Future Improvements

- External database integration
- User authentication
- Advanced forecasting
- Multi-user financial tracking

## 👩‍💻 Author

Shruti Kumari

Data Analytics | Python | SQL | Excel | Streamlit