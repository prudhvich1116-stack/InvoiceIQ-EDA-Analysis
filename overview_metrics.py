import pandas as pd
import os

print("=" * 60)
print("INVOICEIQ - OVERVIEW METRICS ANALYSIS")
print("=" * 60)

os.makedirs("overview_metrics", exist_ok=True)

print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset Loaded:", df.shape)

# 1. Total Invoices

total_invoices = len(df)

# 2. Total Invoice Amount

total_invoice_amount = df["total_amount"].sum()

# 3. Outstanding Invoices
# Pending and Overdue are unpaid statuses.

outstanding = df[
    df["payment_status"].isin(["Pending", "Overdue"])
].copy()

outstanding_count = len(outstanding)

outstanding_amount = outstanding["total_amount"].sum()

# 4. Past Due Invoices

past_due = df[
    df["payment_status"] == "Overdue"
].copy()

past_due_count = len(past_due)

past_due_amount = past_due["total_amount"].sum()

# 5. Cancelled Invoices

cancelled_count = (
    df["payment_status"] == "Cancelled"
).sum()

# Display Results

print("\n" + "=" * 60)
print("INVOICEIQ - DASHBOARD OVERVIEW")
print("=" * 60)

print("\nTotal Invoices:", total_invoices)

print("Total Invoice Amount:",
      round(total_invoice_amount, 2))

print("\nOutstanding Invoices:", outstanding_count)

print("Outstanding Amount:",
      round(outstanding_amount, 2))

print("\nPast Due Invoices:", past_due_count)

print("Past Due Amount:",
      round(past_due_amount, 2))

print("\nCancelled Invoices:", cancelled_count)

print("\nOutstanding Percentage:",
      round(outstanding_count / total_invoices * 100, 2), "%")

print("\nPast Due Percentage:",
      round(past_due_count / total_invoices * 100, 2), "%")

# Save Report

report = pd.DataFrame({
    "Metric": [
        "Total Invoices",
        "Total Invoice Amount",
        "Outstanding Invoices",
        "Outstanding Amount",
        "Past Due Invoices",
        "Past Due Amount",
        "Cancelled Invoices"
    ],
    "Value": [
        total_invoices,
        total_invoice_amount,
        outstanding_count,
        outstanding_amount,
        past_due_count,
        past_due_amount,
        cancelled_count
    ]
})

report.to_csv(
    "overview_metrics/overview_metrics.csv",
    index=False
)

print("\nOverview Metrics Analysis Completed!")
print("Report saved in overview_metrics folder.")