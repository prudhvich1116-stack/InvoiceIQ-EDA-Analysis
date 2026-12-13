import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("INVOICEIQ - CUSTOMER ANALYSIS")
print("=" * 60)

os.makedirs("customer_analysis", exist_ok=True)

print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset Loaded:", df.shape)

# 1. Customer Invoice Summary

customer_summary = df.groupby(
    ["customer_id", "customer_name"]
).agg(
    total_invoices=("invoice_id", "count"),
    total_invoice_amount=("total_amount", "sum"),
    average_invoice_amount=("total_amount", "mean"),
    overdue_invoices=("is_overdue", "sum"),
    paid_invoices=("paid_flag", "sum")
).reset_index()

customer_summary["overdue_percentage"] = (
    customer_summary["overdue_invoices"] /
    customer_summary["total_invoices"]
) * 100

customer_summary.to_csv(
    "customer_analysis/customer_summary.csv",
    index=False
)

print("\n1. TOP 10 CUSTOMERS BY INVOICE VALUE")

top_customers = customer_summary.sort_values(
    "total_invoice_amount",
    ascending=False
).head(10)

print(top_customers.to_string(index=False))

# Chart 1
plt.figure(figsize=(12, 6))

plt.bar(
    top_customers["customer_name"],
    top_customers["total_invoice_amount"]
)

plt.title("Top 10 Customers by Invoice Value")
plt.xlabel("Customer")
plt.ylabel("Total Invoice Amount")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "customer_analysis/top_customers.png"
)

plt.close()

# 2. Customers with Highest Overdue Invoices

print("\n2. TOP 10 CUSTOMERS BY OVERDUE INVOICES")

top_overdue = customer_summary.sort_values(
    "overdue_invoices",
    ascending=False
).head(10)

print(top_overdue.to_string(index=False))

# Chart 2
plt.figure(figsize=(12, 6))

plt.bar(
    top_overdue["customer_name"],
    top_overdue["overdue_invoices"]
)

plt.title("Top 10 Customers by Overdue Invoice Count")
plt.xlabel("Customer")
plt.ylabel("Overdue Invoices")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "customer_analysis/top_overdue_customers.png"
)

plt.close()

# 3. Repeat Customer Analysis

repeat_customers = customer_summary[
    customer_summary["total_invoices"] > 1
]

print("\n3. REPEAT CUSTOMER ANALYSIS")

print("Total Unique Customers:", len(customer_summary))

print("Repeat Customers:", len(repeat_customers))

print(
    "Repeat Customer Percentage:",
    round(
        len(repeat_customers) / len(customer_summary) * 100,
        2
    )
)

# Chart 3
plt.figure(figsize=(8, 6))

plt.bar(
    ["Single Invoice", "Repeat Customer"],
    [
        len(customer_summary) - len(repeat_customers),
        len(repeat_customers)
    ]
)

plt.title("Single vs Repeat Customers")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    "customer_analysis/repeat_customer_analysis.png"
)

plt.close()

# 4. Payment Behaviour Analysis

print("\n4. PAYMENT BEHAVIOUR")

payment_behaviour = df.groupby(
    "payment_status"
).size()

print(payment_behaviour)

# Chart 4
plt.figure(figsize=(9, 6))

payment_behaviour.plot(
    kind="bar",
    title="Customer Invoice Payment Status Distribution"
)

plt.xlabel("Payment Status")
plt.ylabel("Invoice Count")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "customer_analysis/payment_behaviour.png"
)

plt.close()

# 5. Late Payment Data Validation

paid = df[df["payment_status"] == "Paid"]

print("\n5. LATE PAYMENT VALIDATION")

print(
    "Paid Invoices:",
    len(paid)
)

print(
    "Paid Late Flag Distribution:"
)

print(
    paid["paid_late_flag"].value_counts(dropna=False)
)

print("\nCustomer Analysis Completed Successfully!")

print("All reports and charts saved in customer_analysis folder.")