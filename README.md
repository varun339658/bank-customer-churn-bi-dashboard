# 📊 Bank Customer Churn Risk Analysis Dashboard

## 🔍 Project Overview

This project presents an end-to-end Business Intelligence solution to analyze customer churn patterns for a multistate bank. The objective was to identify high-risk customer segments, uncover churn trends, and generate actionable insights to support customer retention strategies.

The solution integrates Python-based ETL processing, SQL-driven business analysis, and an interactive Power BI dashboard.

---

## 🎯 Business Objectives

- Calculate overall customer churn rate
- Identify churn trends by country
- Analyze churn behavior across age groups
- Compare churn between active and inactive members
- Enable interactive filtering for deeper insights

---

## 🛠 Tech Stack & Tools

### 🔹 Programming & Data Processing
- Python
- Pandas

### 🔹 Database & Querying
- SQLite
- SQL (Aggregation, GROUP BY, KPI calculations)

### 🔹 Business Intelligence & Visualization
- Power BI Desktop
- KPI Cards
- Clustered Bar Charts
- Column Charts
- Interactive Slicers
- Data Modeling & DAX Measures

---

## 🔄 Project Workflow

### 1️⃣ ETL Process (Python)

- Loaded raw banking dataset (CSV)
- Removed unnecessary columns
- Handled missing values
- Created derived features:
  - `Age_Group`
  - `Balance_Category`
  - `Activity_Status`
  - `Churn_Status`
- Exported cleaned dataset for analysis

---

### 2️⃣ SQL Business Analysis

Performed structured analysis including:

- ✅ Total Customers: **10,000**
- ✅ Overall Churn Rate: **20.37%**
- ✅ Churn Rate by Country
- ✅ Churn Rate by Age Group
- ✅ Churn Rate by Activity Status

---

### 3️⃣ Power BI Dashboard Development

Built a fully interactive dashboard including:

- 📌 Total Customers KPI
- 📌 Overall Churn Rate KPI
- 📌 Customer Churn Rate by Country
- 📌 Customer Churn Rate by Age Group
- 📌 Customer Churn Rate by Activity Status
- 📌 Country Filter (Slicer)

---

## 📊 Key Insights

- Overall churn rate is **20.37%**
- Germany shows the highest churn rate (~32%)
- Senior customers have the highest churn probability (~51%)
- Inactive customers are significantly more likely to churn than active members
- Mid-age and young customers show relatively lower churn risk

---

## 📷 Dashboard Preview

![Dashboard Preview](screenshots/screenshotsdashboard_preview.png)

---

## 📁 Project Structure

```
Bank_Churn_BI_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   └── etl.py
│
├── sql/
│   └── analysis.sql
│
├── dashboard/
│   └── Bank_Customer_Churn_Risk_Analysis_Dashboard.pbix
│
├── screenshots/
│   └── dashboard_preview.png
│
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Run ETL Script
```bash
python scripts/etl.py
```

### 2️⃣ Execute SQL Analysis
Use SQLite to run the queries inside `analysis.sql`.

### 3️⃣ Open Dashboard
Open the `.pbix` file in Power BI Desktop to explore the interactive dashboard.

---

## 💡 What This Project Demonstrates

- End-to-end BI workflow (ETL → SQL → Visualization)
- Data cleaning & feature engineering
- KPI creation & DAX usage
- Business insight generation
- Dashboard storytelling
- Professional project structuring for GitHub

---

## 👨‍💻 Author

**Varun**  
Aspiring Data Analyst | Business Intelligence Enthusiast  
Focused on building data-driven decision solutions.
