# Wealth Management – Big Data Final Exam  
Author: ALIYA  
Environment: Snowflake  
Dataset: Multi-Asset (EDHEC)

---

## 1. Project Summary
This project analyzes long-term performance of major asset classes and builds a dashboard for Wealth Management insights using Snowflake.

Technologies used:
- Snowflake SQL
- Snowpark Python Notebook
- Streamlit Dashboard in Snowflake

---

## 2. Data Engineering

### ✔ Raw data ingestion  
CSV file uploaded to `ASSETS_RAW`.

### ✔ Cleaning (Snowpark Notebook)
Steps:
- Parse date column  
- Convert strings to numeric  
- Add YEAR column  
- Save clean table as `ASSETS_CLEAN`  

Notebook file: `ASSETS_CLEANING_NOTEBOOK.ipynb`

---

## 3. SQL Analytics

### Query 1: Average returns  
`SQL Query 1.sql`

### Query 2: Annual performance  
`Assets_data.sql`

---

## 4. Wealth Management Dashboard (Streamlit)

Dashboard includes:
- Asset performance over time  
- Volatility comparison  
- Correlation heatmap  
- Filters  

File: `WEALTH_DASHBOARD.py`

---

## 5. Machine Learning Component (Optional)
A small regression model predicting next-month US Equity returns.

File: `ml_regression.py`

---

## 6. How to Run
1. Run SQL scripts in Snowflake  
2. Open and run Snowpark Notebook  
3. Open Streamlit → WEALTH_DASHBOARD  

---

## 7. Deliverable  
This GitHub repository link is submitted for Moodle final exam.
