import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ============================================================
# CUSTOMER CHURN & RETENTION ANALYTICS
# PHASE 4 — DATA CLEANING + EXPLORATORY DATA ANALYSIS
# ============================================================


# ============================================================
# 1. FILE PATHS
# ============================================================

input_file = "data/customer_churn.csv"
output_file = "data/customer_churn_cleaned.csv"
screenshots_folder = "screenshots"

os.makedirs(screenshots_folder, exist_ok=True)


# ============================================================
# 2. LOAD RAW DATA
# ============================================================

print("\n========================================")
print("1. LOADING RAW DATA")
print("========================================")

df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)


# ============================================================
# 3. CHECK TOTALCHARGES
# ============================================================

print("\n========================================")
print("2. CHECKING TOTALCHARGES")
print("========================================")

blank_total_charges = (
    df["TotalCharges"]
    .astype(str)
    .str.strip()
    .eq("")
    .sum()
)

print("Blank/whitespace TotalCharges values:", blank_total_charges)


# ============================================================
# 4. CLEAN TOTALCHARGES
# ============================================================

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"].astype(str).str.strip(),
    errors="coerce"
)

print(
    "Missing TotalCharges after conversion:",
    df["TotalCharges"].isnull().sum()
)


# ============================================================
# 5. HANDLE MISSING TOTALCHARGES
# ============================================================

# Customers with zero tenure have no accumulated charges.
# Therefore, their TotalCharges should be 0.

df.loc[
    df["TotalCharges"].isnull() & (df["tenure"] == 0),
    "TotalCharges"
] = 0


# ============================================================
# 6. CHECK REMAINING MISSING VALUES
# ============================================================

print("\n========================================")
print("3. MISSING VALUE CHECK")
print("========================================")

missing_values = df.isnull().sum()

remaining_missing = missing_values[missing_values > 0]

if len(remaining_missing) == 0:
    print("No missing values remaining.")
else:
    print(remaining_missing)


# ============================================================
# 7. REMOVE DUPLICATES
# ============================================================

duplicates = df.duplicated().sum()

print("\n========================================")
print("4. DUPLICATE CHECK")
print("========================================")

print("Duplicate rows found:", duplicates)

df = df.drop_duplicates()

print("Dataset shape after duplicate removal:", df.shape)


# ============================================================
# 8. VERIFY DATA TYPES
# ============================================================

print("\n========================================")
print("5. DATA TYPES AFTER CLEANING")
print("========================================")

print(df.dtypes)


# ============================================================
# 9. SAVE CLEANED DATASET
# ============================================================

df.to_csv(output_file, index=False)

print("\n========================================")
print("6. CLEANED DATASET SAVED")
print("========================================")

print("File:", output_file)
print("Final dataset shape:", df.shape)


# ============================================================
# 10. EDA — CUSTOMER CHURN OVERVIEW
# ============================================================

print("\n========================================")
print("7. CUSTOMER CHURN OVERVIEW")
print("========================================")

total_customers = len(df)

churned_customers = (
    df["Churn"] == "Yes"
).sum()

retained_customers = (
    df["Churn"] == "No"
).sum()

churn_rate = (
    churned_customers / total_customers * 100
)

retention_rate = (
    retained_customers / total_customers * 100
)

print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print(f"Churn Rate: {churn_rate:.2f}%")
print(f"Retention Rate: {retention_rate:.2f}%")


# ============================================================
# 11. CHURN DISTRIBUTION CHART
# ============================================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Churn"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/01_churn_distribution.png",
    dpi=300
)

plt.close()


# ============================================================
# 12. CHURN BY CONTRACT
# ============================================================

contract_result = (
    df.groupby("Contract")
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=(
            "Churn",
            lambda x: (x == "Yes").sum()
        )
    )
    .reset_index()
)

contract_result["Churn_Rate_%"] = (
    contract_result["Churned_Customers"]
    / contract_result["Total_Customers"]
    * 100
).round(2)

print("\n========================================")
print("8. CHURN BY CONTRACT")
print("========================================")

print(
    contract_result
    .sort_values("Churn_Rate_%", ascending=False)
    .to_string(index=False)
)


plt.figure(figsize=(9, 5))

sns.barplot(
    data=contract_result,
    x="Contract",
    y="Churn_Rate_%"
)

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/02_churn_by_contract.png",
    dpi=300
)

plt.close()


# ============================================================
# 13. CHURN BY TENURE
# ============================================================

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

tenure_result = (
    df.groupby("TenureGroup", observed=False)
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=(
            "Churn",
            lambda x: (x == "Yes").sum()
        )
    )
    .reset_index()
)

tenure_result["Churn_Rate_%"] = (
    tenure_result["Churned_Customers"]
    / tenure_result["Total_Customers"]
    * 100
).round(2)

print("\n========================================")
print("9. CHURN BY TENURE")
print("========================================")

print(
    tenure_result.to_string(index=False)
)


plt.figure(figsize=(9, 5))

sns.barplot(
    data=tenure_result,
    x="TenureGroup",
    y="Churn_Rate_%"
)

plt.title("Churn Rate by Customer Tenure")
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/03_churn_by_tenure.png",
    dpi=300
)

plt.close()


# ============================================================
# 14. CHURN BY PAYMENT METHOD
# ============================================================

payment_result = (
    df.groupby("PaymentMethod")
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=(
            "Churn",
            lambda x: (x == "Yes").sum()
        )
    )
    .reset_index()
)

payment_result["Churn_Rate_%"] = (
    payment_result["Churned_Customers"]
    / payment_result["Total_Customers"]
    * 100
).round(2)

payment_result = payment_result.sort_values(
    "Churn_Rate_%",
    ascending=False
)

print("\n========================================")
print("10. CHURN BY PAYMENT METHOD")
print("========================================")

print(
    payment_result.to_string(index=False)
)


plt.figure(figsize=(10, 5))

sns.barplot(
    data=payment_result,
    x="Churn_Rate_%",
    y="PaymentMethod"
)

plt.title("Churn Rate by Payment Method")
plt.xlabel("Churn Rate (%)")
plt.ylabel("Payment Method")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/04_churn_by_payment.png",
    dpi=300
)

plt.close()


# ============================================================
# 15. CHURN BY INTERNET SERVICE
# ============================================================

internet_result = (
    df.groupby("InternetService")
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=(
            "Churn",
            lambda x: (x == "Yes").sum()
        )
    )
    .reset_index()
)

internet_result["Churn_Rate_%"] = (
    internet_result["Churned_Customers"]
    / internet_result["Total_Customers"]
    * 100
).round(2)

internet_result = internet_result.sort_values(
    "Churn_Rate_%",
    ascending=False
)

print("\n========================================")
print("11. CHURN BY INTERNET SERVICE")
print("========================================")

print(
    internet_result.to_string(index=False)
)


plt.figure(figsize=(9, 5))

sns.barplot(
    data=internet_result,
    x="InternetService",
    y="Churn_Rate_%"
)

plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/05_churn_by_internet.png",
    dpi=300
)

plt.close()


# ============================================================
# 16. CHURN BY MONTHLY CHARGES
# ============================================================

df["ChargeGroup"] = pd.qcut(
    df["MonthlyCharges"],
    q=4,
    labels=[
        "Low",
        "Medium",
        "High",
        "Very High"
    ]
)

charge_result = (
    df.groupby("ChargeGroup", observed=False)
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=(
            "Churn",
            lambda x: (x == "Yes").sum()
        ),
        Average_Monthly_Charge=(
            "MonthlyCharges",
            "mean"
        )
    )
    .reset_index()
)

charge_result["Churn_Rate_%"] = (
    charge_result["Churned_Customers"]
    / charge_result["Total_Customers"]
    * 100
).round(2)

charge_result["Average_Monthly_Charge"] = (
    charge_result["Average_Monthly_Charge"]
    .round(2)
)

print("\n========================================")
print("12. CHURN BY MONTHLY CHARGES")
print("========================================")

print(
    charge_result.to_string(index=False)
)


plt.figure(figsize=(9, 5))

sns.barplot(
    data=charge_result,
    x="ChargeGroup",
    y="Churn_Rate_%"
)

plt.title("Churn Rate by Monthly Charges")
plt.xlabel("Monthly Charge Group")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()

plt.savefig(
    f"{screenshots_folder}/06_churn_by_charges.png",
    dpi=300
)

plt.close()


# ============================================================
# 17. CHURN BY CUSTOMER SERVICES
# ============================================================

services = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport"
]

print("\n========================================")
print("13. CHURN BY CUSTOMER SERVICES")
print("========================================")

for service in services:

    service_result = (
        df.groupby(service)
        .agg(
            Total_Customers=("customerID", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    service_result["Churn_Rate_%"] = (
        service_result["Churned_Customers"]
        / service_result["Total_Customers"]
        * 100
    ).round(2)

    print(f"\n--- {service} ---")

    print(
        service_result.to_string(index=False)
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=service_result,
        x=service,
        y="Churn_Rate_%"
    )

    plt.title(f"Churn Rate by {service}")
    plt.xlabel(service)
    plt.ylabel("Churn Rate (%)")

    plt.xticks(rotation=20)

    plt.tight_layout()

    filename = (
        f"{screenshots_folder}/"
        f"{service.lower()}_churn.png"
    )

    plt.savefig(
        filename,
        dpi=300
    )

    plt.close()


# ============================================================
# 18. FINAL EDA SUMMARY
# ============================================================

print("\n========================================")
print("14. FINAL EDA SUMMARY")
print("========================================")

highest_contract = contract_result.loc[
    contract_result["Churn_Rate_%"].idxmax()
]

highest_tenure = tenure_result.loc[
    tenure_result["Churn_Rate_%"].idxmax()
]

highest_payment = payment_result.iloc[0]

highest_internet = internet_result.iloc[0]

highest_charge = charge_result.loc[
    charge_result["Churn_Rate_%"].idxmax()
]

print(
    f"Overall Churn Rate: {churn_rate:.2f}%"
)

print(
    f"Highest Contract Churn: "
    f"{highest_contract['Contract']} "
    f"({highest_contract['Churn_Rate_%']:.2f}%)"
)

print(
    f"Highest Tenure-Group Churn: "
    f"{highest_tenure['TenureGroup']} "
    f"({highest_tenure['Churn_Rate_%']:.2f}%)"
)

print(
    f"Highest Payment-Method Churn: "
    f"{highest_payment['PaymentMethod']} "
    f"({highest_payment['Churn_Rate_%']:.2f}%)"
)

print(
    f"Highest Internet-Service Churn: "
    f"{highest_internet['InternetService']} "
    f"({highest_internet['Churn_Rate_%']:.2f}%)"
)

print(
    f"Highest Charge-Group Churn: "
    f"{highest_charge['ChargeGroup']} "
    f"({highest_charge['Churn_Rate_%']:.2f}%)"
)


# ============================================================
# 19. COMPLETION MESSAGE
# ============================================================

print("\n========================================")
print("PHASE 4 — PYTHON EDA COMPLETED")
print("========================================")

print("\nEDA charts saved in:")
print(screenshots_folder)

print("\nProject files generated:")
print("- customer_churn_cleaned.csv")
print("- EDA visualization charts")

print("\nNext phase:")
print("SQL BUSINESS ANALYSIS")