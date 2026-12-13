import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("INVOICEIQ - INVOICE AGING ANALYSIS")
print("=" * 60)

# Create output folder
os.makedirs("invoice_aging", exist_ok=True)

# Load dataset
print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset Loaded:", df.shape)

# Convert date columns
df["invoice_date"] = pd.to_datetime(df["invoice_date"])
df["due_date"] = pd.to_datetime(df["due_date"])
df["payment_date"] = pd.to_datetime(df["payment_date"])

# Reporting date
# Dataset ends in 2023, so use a fixed reporting date.
reporting_date = pd.Timestamp("2024-03-01")

# Select unpaid invoices
unpaid = df[
    df["payment_status"].isin(["Pending", "Overdue"])
].copy()

# Calculate days past due
unpaid["days_past_due"] = (
    reporting_date - unpaid["due_date"]
).dt.days

# Keep only invoices past their due date
unpaid = unpaid[
    unpaid["days_past_due"] > 0
].copy()

# Calculate days past due
unpaid["days_past_due"] = (
    reporting_date - unpaid["due_date"]
).dt.days.clip(lower=0)

# Create aging categories
def aging_category(days):
    if days <= 30:
        return "0-30 Days"
    elif days <= 60:
        return "31-60 Days"
    elif days <= 90:
        return "61-90 Days"
    else:
        return "90+ Days"

unpaid["aging_category"] = unpaid["days_past_due"].apply(
    aging_category
)

# Aging summary
aging_summary = unpaid.groupby("aging_category").agg(
    invoice_count=("invoice_id", "count"),
    outstanding_amount=("total_amount", "sum"),
    average_amount=("total_amount", "mean")
)

category_order = [
    "0-30 Days",
    "31-60 Days",
    "61-90 Days",
    "90+ Days"
]

aging_summary = aging_summary.reindex(category_order)

print("\nINVOICE AGING SUMMARY")
print(aging_summary)

# Save CSV
aging_summary.to_csv(
    "invoice_aging/invoice_aging_summary.csv"
)

unpaid.to_csv(
    "invoice_aging/unpaid_invoice_aging_details.csv",
    index=False
)

# Chart 1: Invoice count by aging category
plt.figure(figsize=(10, 6))

aging_summary["invoice_count"].plot(
    kind="bar",
    title="Invoice Count by Aging Category"
)

plt.xlabel("Aging Category")
plt.ylabel("Number of Invoices")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "invoice_aging/invoice_count_by_aging.png"
)

plt.close()

# Chart 2: Outstanding amount by aging category
plt.figure(figsize=(10, 6))

aging_summary["outstanding_amount"].plot(
    kind="bar",
    title="Outstanding Amount by Aging Category"
)

plt.xlabel("Aging Category")
plt.ylabel("Outstanding Amount")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "invoice_aging/outstanding_amount_by_aging.png"
)

plt.close()

print("\nTotal Unpaid Invoices:", len(unpaid))

print(
    "Total Outstanding Amount:",
    unpaid["total_amount"].sum()
)

print("\nInvoice Aging Analysis Completed Successfully!")
print("Reports and charts saved inside invoice_aging folder.")