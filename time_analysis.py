import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("INVOICEIQ - TIME SERIES ANALYSIS")
print("=" * 60)

os.makedirs("time_analysis", exist_ok=True)

print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")

df["invoice_date"] = pd.to_datetime(df["invoice_date"])
df["due_date"] = pd.to_datetime(df["due_date"])

print("Dataset Loaded:", df.shape)

# 1. Monthly Invoice Volume

df["invoice_month"] = df["invoice_date"].dt.to_period("M")

monthly_volume = df.groupby(
    "invoice_month"
).size()

print("\n1. MONTHLY INVOICE VOLUME")
print(monthly_volume.head(15))

monthly_volume.to_csv(
    "time_analysis/monthly_invoice_volume.csv"
)

plt.figure(figsize=(14, 6))

monthly_volume.plot()

plt.title("Monthly Invoice Volume")
plt.xlabel("Month")
plt.ylabel("Invoice Count")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "time_analysis/monthly_invoice_volume.png"
)

plt.close()


# 2. Monthly Payment Status

monthly_status = pd.crosstab(
    df["invoice_date"].dt.month,
    df["payment_status"],
    normalize="index"
) * 100

print("\n2. MONTHLY PAYMENT STATUS (%)")
print(monthly_status.round(2))

monthly_status.to_csv(
    "time_analysis/monthly_payment_status.csv"
)


# 3. Month-End Analysis

df["invoice_day"] = df["invoice_date"].dt.day

df["month_period"] = df["invoice_date"].dt.days_in_month

df["month_end"] = (
    df["invoice_day"] >= df["month_period"] - 2
)

month_end_analysis = df.groupby(
    "month_end"
)["payment_status"].value_counts(
    normalize=True
).unstack() * 100

print("\n3. MONTH-END PAYMENT STATUS (%)")
print(month_end_analysis.round(2))

month_end_analysis.to_csv(
    "time_analysis/month_end_analysis.csv"
)


# 4. Quarter-End Analysis

df["quarter_period"] = df["invoice_date"].dt.quarter

df["quarter_month"] = df["invoice_date"].dt.month % 3

df["quarter_end"] = (
    (df["invoice_date"].dt.month % 3 == 0)
    & (df["invoice_day"] >= 29)
)

quarter_analysis = df.groupby(
    "quarter_end"
)["payment_status"].value_counts(
    normalize=True
).unstack() * 100

print("\n4. QUARTER-END PAYMENT STATUS (%)")
print(quarter_analysis.round(2))

quarter_analysis.to_csv(
    "time_analysis/quarter_end_analysis.csv"
)


# 5. Monthly Overdue Trends

monthly_overdue = df.groupby(
    df["invoice_date"].dt.to_period("M")
)["is_overdue"].mean() * 100

print("\n5. MONTHLY OVERDUE RATE (%)")
print(monthly_overdue.head(15).round(2))

monthly_overdue.to_csv(
    "time_analysis/monthly_overdue_rate.csv"
)

plt.figure(figsize=(14, 6))

monthly_overdue.plot()

plt.title("Monthly Overdue Rate")
plt.xlabel("Month")
plt.ylabel("Overdue Percentage")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "time_analysis/monthly_overdue_rate.png"
)

plt.close()


print("\n" + "=" * 60)
print("TIME SERIES ANALYSIS COMPLETED!")
print("=" * 60)

print("\nAll reports and graphs saved in time_analysis/")