# Customer Churn & Retention Analytics Dashboard

## 📊 Project Overview

Customer Churn & Retention Analytics is an interactive **Power BI dashboard** designed to analyze customer churn, retention, revenue exposure, and high-risk customer segments.

The dashboard transforms customer data into meaningful business insights by analyzing churn patterns across contract type, tenure, internet service, payment method, customer type, partner/dependent status, and support services.

The project consists of **three interactive dashboard pages**:

1. Executive Overview
2. Customer Risk & Churn Analysis
3. Customer Revenue & Risk Analysis

---

## 🎯 Project Objectives

- Analyze overall customer churn and retention performance.
- Identify customer segments with higher churn rates.
- Understand the relationship between customer tenure and churn.
- Analyze churn across different contract and service types.
- Identify revenue exposure associated with churned customers.
- Compare churn behavior across payment methods and customer characteristics.
- Provide an interactive dashboard for business decision-making.

---

## 🛠️ Tools & Technologies

- **Microsoft Power BI**
- **DAX**
- **Power Query**
- **Data Visualization**
- **Business Intelligence**
- **Data Analysis**

---

## 📌 Dashboard Pages

### 1. Executive Overview

The Executive Overview provides a high-level summary of customer churn and retention performance.

### Key KPIs

- Total Customers: **7K**
- Churned Customers: **2K**
- Churn Rate: **26.54%**
- Retention Rate: **73.46%**
- Revenue at Risk: **30.50%**
- Monthly Revenue: **456.12K**

### Visualizations

- Churn Rate by Contract
- Churn Rate by Tenure Group
- Churn Rate by Service
- Churn Rate by Internet Service
- Churn Rate by Customer Type
- Churn Rate by Payment Method
- Churn Rate by Phone Service

---

### 2. Customer Risk & Churn Analysis

This page focuses on identifying customer segments with higher churn risk.

### Analysis Includes

- Churn Rate by Gender
- Churn Rate by Partner Status
- Churn Rate by Dependents
- Churn Rate by Charge Group
- Churn Rate by Technical Support
- Churn Rate by Paperless Billing

This analysis helps identify customer characteristics and service-related factors associated with higher churn.

---

### 3. Customer Revenue & Risk Analysis

This page focuses on the financial impact of customer churn.

### Analysis Includes

- Average Monthly Charges by Churn Status
- Average Total Charges by Churn Status
- Monthly Revenue by Churn Status
- Customer Churn Distribution
- Revenue at Risk by Contract Type
- Customer Churn Risk Factors

The page helps understand how customer churn can affect revenue and highlights contract types associated with higher revenue exposure.

---

## 🔍 Key Insights

Based on the dashboard analysis:

- The overall customer churn rate is **26.54%**, while the retention rate is **73.46%**.
- Customers with **month-to-month contracts** show substantially higher churn compared with customers on longer-term contracts.
- Customers using **fiber optic internet service** have a higher churn rate compared with DSL and customers without internet service.
- Customers without a partner or dependents show higher churn rates than customers with these relationships.
- Customers in the **High and Very High charge groups** show higher churn rates.
- Customers without technical support have a considerably higher churn rate than customers who have technical support.
- Electronic payment methods show a higher churn rate compared with the other payment methods analyzed.
- Churned customers contribute to a significant portion of the overall revenue exposure.

---

## 📈 Business Recommendations

Based on the analysis, businesses could:

- Encourage customers to move from **month-to-month contracts to longer-term contracts** through loyalty benefits or discounts.
- Investigate customer experience issues among **fiber optic users**.
- Provide additional support and engagement for customers without technical support.
- Develop targeted retention campaigns for customers in **high and very high charge groups**.
- Identify customers showing multiple high-risk characteristics and prioritize them for retention campaigns.
- Monitor revenue exposure from high-risk customer segments.

---

## 📂 Project Structure

```text
Customer-Churn-Retention-Analytics/
│
├── powerbi/
│   ├── Customer Churn Analysis.pbix
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   └── README.md
│
├── python/
│   ├── churn_eda.py
│   └── run_sql_analysis.py
│
├── screenshots/
│   ├── 01_churn_distribution.png
│   ├── 02_churn_by_contract.png
│   ├── 03_churn_by_tenure.png
│   ├── 04_churn_by_payment.png
│   ├── 05_churn_by_internet.png
│   ├── 06_churn_by_charges.png
│   ├── deviceprotection_churn.png
│   ├── onlinebackup_churn.png
│   ├── onlinesecurity_churn.png
│   └── techsupport_churn.png
│
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_customer_analysis.sql
│   ├── 03_churn_analysis.sql
│   └── 04_retention_analysis.sql
│
├── README.md
└── requirements.txt