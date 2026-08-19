# 📊 Customer Churn & Retention Analytics Dashboard

An interactive **Power BI Business Intelligence project** that analyzes customer churn, retention, revenue exposure, and high-risk customer segments.

The project combines **Power BI, DAX, Power Query, SQL, and Python** to transform customer data into meaningful business insights and support data-driven retention decisions.

---

## 📌 Project Overview

Customer churn is an important business problem because losing customers directly affects revenue and long-term growth.

This project analyzes customer behavior and identifies the factors associated with customer churn. The Power BI dashboard provides an interactive view of:

- Customer churn and retention
- Contract and tenure patterns
- Internet and support services
- Payment methods
- Customer characteristics
- Revenue exposure
- High-risk customer segments

The dashboard consists of **three interactive pages** designed for different levels of analysis.

---

## 🎯 Project Objectives

- Analyze overall customer churn and retention performance.
- Identify customer segments with higher churn rates.
- Understand the relationship between customer tenure and churn.
- Analyze churn across different contract and service types.
- Identify revenue exposure associated with churned customers.
- Compare churn behavior across customer characteristics.
- Identify important factors associated with customer churn.
- Provide actionable business recommendations for customer retention.

---

## 🛠️ Tools & Technologies

| Technology | Purpose |
|---|---|
| **Microsoft Power BI** | Interactive dashboard and visualization |
| **DAX** | Measures and KPI calculations |
| **Power Query** | Data transformation and preparation |
| **SQL** | Customer and churn analysis |
| **Python** | Exploratory data analysis |
| **Git & GitHub** | Project version control |

---

# 📊 Power BI Dashboard

## 1️⃣ Executive Overview

The Executive Overview provides a high-level summary of customer churn and retention performance.

### Key KPIs

- **Total Customers:** 7K
- **Churned Customers:** 2K
- **Churn Rate:** 26.54%
- **Retention Rate:** 73.46%
- **Revenue at Risk:** 30.50%
- **Monthly Revenue:** 456.12K

### Visualizations

- Churn Rate by Contract
- Churn Rate by Tenure Group
- Churn Rate by Service
- Churn Rate by Internet Service
- Churn Rate by Customer Type
- Churn Rate by Payment Method
- Churn Rate by Phone Service

### Dashboard Preview

![Executive Overview](powerbi/image1.png)

---

## 2️⃣ Customer Risk & Churn Analysis

This page focuses on identifying customer segments with higher churn risk.

### Analysis Includes

- Churn Rate by Gender
- Churn Rate by Partner Status
- Churn Rate by Dependents
- Churn Rate by Charge Group
- Churn Rate by Technical Support
- Churn Rate by Paperless Billing

This analysis helps identify customer characteristics and service-related factors associated with higher churn.

### Dashboard Preview

![Customer Risk & Churn Analysis](powerbi/image2.png)

---

## 3️⃣ Customer Revenue & Risk Analysis

This page focuses on understanding the financial impact of customer churn.

### Analysis Includes

- Average Monthly Charges by Churn Status
- Average Total Charges by Churn Status
- Monthly Revenue by Churn Status
- Customer Churn Distribution
- Revenue at Risk by Contract Type
- Customer Churn Risk Factors

This analysis helps understand revenue exposure and highlights customer groups that may require retention strategies.

### Dashboard Preview

![Customer Revenue & Risk Analysis](powerbi/image3.png)

---

# 🔍 Key Insights

Based on the dashboard analysis:

- The overall customer churn rate is **26.54%**, while the retention rate is **73.46%**.
- Customers with **month-to-month contracts** show substantially higher churn compared with customers on longer-term contracts.
- Customers using **fiber optic internet service** have a higher churn rate compared with DSL and customers without internet service.
- Customers without a partner or dependents show higher churn rates than customers with these relationships.
- Customers in the **High and Very High charge groups** show higher churn rates.
- Customers without technical support have a considerably higher churn rate than customers who have technical support.
- **Electronic payment methods** show a higher churn rate compared with the other payment methods analyzed.
- Churned customers contribute to a significant portion of the overall revenue exposure.

---

# 💡 Business Recommendations

Based on the analysis, businesses could:

### 1. Encourage Long-Term Contracts
Provide loyalty benefits, discounts, or incentives to encourage month-to-month customers to move to longer-term contracts.

### 2. Improve Fiber Optic Customer Experience
Investigate service quality, pricing, technical issues, and customer satisfaction among fiber optic users.

### 3. Strengthen Technical Support
Provide proactive technical assistance to customers who do not currently have technical support.

### 4. Target High-Charge Customers
Develop targeted retention campaigns for customers in the High and Very High charge groups.

### 5. Identify High-Risk Customers
Combine multiple risk factors to identify customers who are most likely to churn and prioritize them for retention campaigns.

### 6. Monitor Revenue Exposure
Track revenue associated with high-risk customer segments to understand the potential financial impact of churn.

---

# 📁 Project Structure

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