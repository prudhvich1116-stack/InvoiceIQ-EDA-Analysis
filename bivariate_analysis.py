import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("INVOICEIQ - BIVARIATE ANALYSIS")
print("=" * 60)

os.makedirs("bivariate_analysis", exist_ok=True)

print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")
# Convert date columns
df["invoice_date"] = pd.to_datetime(df["invoice_date"])
df["due_date"] = pd.to_datetime(df["due_date"])

# Calculate payment terms
df["payment_terms_days"] = (
    df["due_date"] - df["invoice_date"]
).dt.days

print("\nPayment Terms Calculated Successfully!")
print(df["payment_terms_days"].value_counts().sort_index())

print("Dataset Loaded:", df.shape)

# 1. Invoice Amount vs Payment Status

print("\n1. INVOICE AMOUNT BY PAYMENT STATUS")

amount_analysis = df.groupby("payment_status")[
    "total_amount"
].agg(["count", "mean", "median", "sum"])

print(amount_analysis)

amount_analysis.to_csv(
    "bivariate_analysis/amount_by_payment_status.csv"
)

plt.figure(figsize=(10, 6))

df.boxplot(
    column="total_amount",
    by="payment_status"
)

plt.title("Invoice Amount by Payment Status")
plt.suptitle("")
plt.xlabel("Payment Status")
plt.ylabel("Invoice Amount")
plt.tight_layout()

plt.savefig(
    "bivariate_analysis/amount_by_status.png"
)

plt.close()

# 2. Payment Terms vs Payment Status

print("\n2. PAYMENT TERMS BY PAYMENT STATUS")

terms_analysis = pd.crosstab(
    df["payment_terms_days"],
    df["payment_status"]
)

print(terms_analysis)

terms_analysis.to_csv(
    "bivariate_analysis/payment_terms_by_status.csv"
)

terms_percentage = pd.crosstab(
    df["payment_terms_days"],
    df["payment_status"],
    normalize="index"
) * 100

print("\nPayment Status Percentage by Payment Terms:")
print(terms_percentage.round(2))

plt.figure(figsize=(10, 6))

terms_percentage.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Payment Status by Payment Terms")
plt.xlabel("Payment Terms (Days)")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "bivariate_analysis/payment_terms_vs_status.png"
)

plt.close()

print("\nBivariate Analysis - Part 1 Completed!")

# ============================================================
# BIVARIATE ANALYSIS - PART 2
# ============================================================

print("\n3. COUNTRY-WISE PAYMENT STATUS")

country_analysis = pd.crosstab(
    df["customer_country"],
    df["payment_status"],
    normalize="index"
) * 100

print(country_analysis.round(2))

country_analysis.to_csv(
    "country_payment_status.csv"
)


print("\n4. MONTH-WISE PAYMENT STATUS")

df["invoice_month"] = df["invoice_date"].dt.month

month_analysis = pd.crosstab(
    df["invoice_month"],
    df["payment_status"],
    normalize="index"
) * 100

print(month_analysis.round(2))

month_analysis.to_csv(
    "monthly_payment_status.csv"
)


print("\n5. WEEKDAY-WISE PAYMENT STATUS")

df["invoice_weekday"] = df["invoice_date"].dt.day_name()

weekday_analysis = pd.crosstab(
    df["invoice_weekday"],
    df["payment_status"],
    normalize="index"
) * 100

print(weekday_analysis.round(2))

weekday_analysis.to_csv(
    "weekday_payment_status.csv"
)


print("\nBivariate Analysis - Part 2 Completed!")