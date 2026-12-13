import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 65)
print("INVOICEIQ - CURRENCY-WISE BUSINESS ANALYSIS")
print("=" * 65)

# Create output folder
os.makedirs("currency_analysis", exist_ok=True)

# Load dataset
print("\nLoading dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset loaded:", df.shape)

sns.set_theme(style="whitegrid")

currencies = sorted(df["currency"].dropna().unique())

print("\nAvailable Currencies:")
print(currencies)


# ------------------------------------------------
# 1. INVOICE AMOUNT DISTRIBUTION BY CURRENCY
# ------------------------------------------------

print("\n1. INVOICE AMOUNT DISTRIBUTION BY CURRENCY")

amount_summary = df.groupby("currency")["total_amount"].agg(
    ["count", "mean", "median", "min", "max", "sum"]
)

print(amount_summary)

amount_summary.to_csv(
    "currency_analysis/invoice_amount_summary.csv"
)

plt.figure(figsize=(12, 7))

sns.boxplot(
    data=df,
    x="currency",
    y="total_amount"
)

plt.title("Invoice Amount Distribution by Currency")
plt.xlabel("Currency")
plt.ylabel("Invoice Amount")

plt.tight_layout()

plt.savefig(
    "currency_analysis/invoice_distribution_by_currency.png"
)

plt.close()

print("Currency Distribution Graph Saved!")


# ------------------------------------------------
# 2. PRODUCT CATEGORY SALES BY CURRENCY
# ------------------------------------------------

print("\n2. PRODUCT CATEGORY SALES BY CURRENCY")

category_currency = pd.pivot_table(
    df,
    values="total_amount",
    index="product_category",
    columns="currency",
    aggfunc="sum"
)

print(category_currency)

category_currency.to_csv(
    "currency_analysis/category_sales_by_currency.csv"
)

fig, axes = plt.subplots(2, 3, figsize=(20, 12))

for currency, ax in zip(currencies, axes.flatten()):

    values = category_currency[currency].sort_values(
        ascending=False
    )

    sns.barplot(
        x=values.values,
        y=values.index,
        ax=ax
    )

    ax.set_title(f"Product Category Sales - {currency}")
    ax.set_xlabel(f"Sales Amount ({currency})")
    ax.set_ylabel("Product Category")

plt.tight_layout()

plt.savefig(
    "currency_analysis/category_sales_by_currency.png"
)

plt.close()

print("Category Sales Analysis Saved!")


# ------------------------------------------------
# 3. PAYMENT METHOD ANALYSIS BY CURRENCY
# ------------------------------------------------

print("\n3. PAYMENT METHOD ANALYSIS BY CURRENCY")

payment_currency = pd.pivot_table(
    df,
    values="total_amount",
    index="payment_method",
    columns="currency",
    aggfunc="mean"
)

print(payment_currency)

payment_currency.to_csv(
    "currency_analysis/payment_method_by_currency.csv"
)

fig, axes = plt.subplots(2, 3, figsize=(20, 12))

for currency, ax in zip(currencies, axes.flatten()):

    values = payment_currency[currency].sort_values(
        ascending=False
    )

    sns.barplot(
        x=values.values,
        y=values.index,
        ax=ax
    )

    ax.set_title(f"Average Invoice Amount - {currency}")
    ax.set_xlabel(f"Average Amount ({currency})")
    ax.set_ylabel("Payment Method")

plt.tight_layout()

plt.savefig(
    "currency_analysis/payment_method_by_currency.png"
)

plt.close()

print("Payment Method Analysis Saved!")


# ------------------------------------------------
# 4. OVERDUE AMOUNT BY CURRENCY
# ------------------------------------------------

print("\n4. OVERDUE AMOUNT BY CURRENCY")

overdue = df[
    df["payment_status"] == "Overdue"
].copy()

overdue_summary = overdue.groupby("currency")[
    "total_amount"
].agg(["count", "mean", "sum"])

print(overdue_summary)

overdue_summary.to_csv(
    "currency_analysis/overdue_summary_by_currency.csv"
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=overdue,
    x="currency",
    y="total_amount",
    estimator="sum",
    errorbar=None
)

plt.title("Total Overdue Invoice Amount by Currency")
plt.xlabel("Currency")
plt.ylabel("Total Overdue Amount")

plt.tight_layout()

plt.savefig(
    "currency_analysis/overdue_amount_by_currency.png"
)

plt.close()

print("Overdue Currency Analysis Saved!")


# ------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------

print("\n" + "=" * 65)
print("CURRENCY-WISE ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("\nTotal Invoices:", len(df))
print("Currencies Analyzed:", len(currencies))
print("Currencies:", currencies)

print("\nAll reports and graphs saved in:")
print("currency_analysis/")