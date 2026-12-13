import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading training dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset loaded:", df.shape)

# 1. Payment Status Distribution
print("\nPayment Status Distribution:")
print(df["payment_status"].value_counts())

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="payment_status",
    order=df["payment_status"].value_counts().index
)

plt.title("Invoice Payment Status Distribution")
plt.xlabel("Payment Status")
plt.ylabel("Number of Invoices")
plt.tight_layout()

plt.savefig("payment_status_distribution.png")
plt.close()

print("\nPayment Status graph saved!")

# 2. Days to Pay Analysis
paid_df = df[df["payment_status"] == "Paid"].copy()

print("\nPaid Invoice Statistics:")
print(paid_df["days_to_pay"].describe())

plt.figure(figsize=(8, 5))

sns.histplot(
    data=paid_df,
    x="days_to_pay",
    bins=30,
    kde=True
)

plt.title("Distribution of Days to Pay")
plt.xlabel("Days to Pay")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig("days_to_pay_distribution.png")
plt.close()

print("\nDays to Pay graph saved!")

print("\nEDA completed successfully!")

# 6. Late Payment Analysis

print("\nLate Payment Analysis:")

paid_df = df[df["payment_status"] == "Paid"].copy()

late_counts = paid_df["paid_late_flag"].value_counts()

print(late_counts)

plt.figure(figsize=(7, 5))

sns.countplot(
    data=paid_df,
    x="paid_late_flag"
)

plt.title("On-Time vs Late Payments")
plt.xlabel("Paid Late Flag (0 = On Time, 1 = Late)")
plt.ylabel("Number of Invoices")

plt.tight_layout()
plt.savefig("late_payment_analysis.png")
plt.close()


# 7. Payment Method Analysis

print("\nPayment Method Distribution:")

print(df["payment_method"].value_counts())

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="payment_method",
    order=df["payment_method"].value_counts().index
)

plt.title("Invoice Distribution by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Invoices")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("payment_method_analysis.png")
plt.close()


# 8. Average Days to Pay by Payment Method

print("\nAverage Days to Pay by Payment Method:")

average_payment = paid_df.groupby(
    "payment_method"
)["days_to_pay"].mean()

print(average_payment)

print("\nAdditional EDA completed successfully!")


# 9. Correlation Analysis

print("\nGenerating Correlation Analysis...")

numeric_df = df.select_dtypes(include=["number"])

correlation = numeric_df.corr()

print("\nCorrelation Matrix:")
print(correlation.round(2))

# Correlation Heatmap

plt.figure(figsize=(14, 10))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Invoice Dataset Correlation Heatmap")
plt.tight_layout()

plt.savefig("correlation_heatmap.png")
plt.close()

print("\nCorrelation heatmap saved!")


# 10. Invoice Amount vs Days to Pay

paid_df = df[df["payment_status"] == "Paid"].copy()

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=paid_df,
    x="total_amount",
    y="days_to_pay",
    alpha=0.4
)

plt.title("Invoice Amount vs Days to Pay")
plt.xlabel("Invoice Amount")
plt.ylabel("Days to Pay")

plt.tight_layout()

plt.savefig("invoice_amount_vs_days_to_pay.png")
plt.close()

print("\nScatter plot saved!")
print("\nCorrelation Analysis Completed Successfully!")