import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("INVOICEIQ - BUSINESS INSIGHTS ANALYSIS")
print("=" * 60)

# Create output directory
os.makedirs("business_insights", exist_ok=True)

# Load dataset
print("\nLoading training dataset...")

df = pd.read_csv("train_invoices_processed.csv")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# Convert date columns
df["invoice_date"] = pd.to_datetime(
    df["invoice_date"], errors="coerce"
)

df["due_date"] = pd.to_datetime(
    df["due_date"], errors="coerce"
)

# Set visualization style
sns.set_theme(style="whitegrid")


# ------------------------------------------------
# 1. INVOICE AMOUNT DISTRIBUTION
# ------------------------------------------------

print("\n1. INVOICE AMOUNT ANALYSIS")

print(df["total_amount"].describe())

plt.figure(figsize=(10, 6))

sns.histplot(
    df["total_amount"],
    bins=50,
    kde=True
)

plt.title("Invoice Amount Distribution")
plt.xlabel("Invoice Amount")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("business_insights/invoice_amount_distribution.png")
plt.close()

print("Invoice Amount Graph Saved!")


# ------------------------------------------------
# 2. PAYMENT STATUS BY CURRENCY
# ------------------------------------------------

print("\n2. PAYMENT STATUS BY CURRENCY")

currency_status = pd.crosstab(
    df["currency"],
    df["payment_status"]
)

print(currency_status)

currency_status.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Payment Status by Currency")
plt.xlabel("Currency")
plt.ylabel("Number of Invoices")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("business_insights/payment_status_by_currency.png")
plt.close()

print("Currency Analysis Graph Saved!")


# ------------------------------------------------
# 3. INVOICE TRENDS BY YEAR
# ------------------------------------------------

print("\n3. YEARLY INVOICE TRENDS")

df["invoice_year"] = df["invoice_date"].dt.year

yearly_invoices = df["invoice_year"].value_counts().sort_index()

print(yearly_invoices)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=yearly_invoices.index,
    y=yearly_invoices.values
)

plt.title("Yearly Invoice Trends")
plt.xlabel("Year")
plt.ylabel("Number of Invoices")

plt.tight_layout()
plt.savefig("business_insights/yearly_invoice_trends.png")
plt.close()

print("Yearly Trends Graph Saved!")


# ------------------------------------------------
# 4. TOP 10 CUSTOMER CITIES
# ------------------------------------------------

print("\n4. TOP 10 CUSTOMER CITIES")

top_cities = df["customer_city"].value_counts().head(10)

print(top_cities)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_cities.values,
    y=top_cities.index
)

plt.title("Top 10 Customer Cities")
plt.xlabel("Number of Invoices")
plt.ylabel("Customer City")

plt.tight_layout()
plt.savefig("business_insights/top_10_customer_cities.png")
plt.close()

print("Customer Cities Graph Saved!")


# ------------------------------------------------
# 5. PRODUCT CATEGORY ANALYSIS
# ------------------------------------------------

print("\n5. PRODUCT CATEGORY ANALYSIS")

category_sales = (
    df.groupby("product_category")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=category_sales.values,
    y=category_sales.index
)

plt.title("Total Sales by Product Category")
plt.xlabel("Total Invoice Amount")
plt.ylabel("Product Category")

plt.tight_layout()
plt.savefig("business_insights/product_category_sales.png")
plt.close()

print("Product Category Graph Saved!")


# ------------------------------------------------
# 6. PAYMENT METHOD VS AVERAGE INVOICE AMOUNT
# ------------------------------------------------

print("\n6. PAYMENT METHOD ANALYSIS")

payment_analysis = (
    df.groupby("payment_method")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(payment_analysis)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=payment_analysis.values,
    y=payment_analysis.index
)

plt.title("Average Invoice Amount by Payment Method")
plt.xlabel("Average Invoice Amount")
plt.ylabel("Payment Method")

plt.tight_layout()
plt.savefig("business_insights/payment_method_analysis.png")
plt.close()

print("Payment Method Graph Saved!")


# ------------------------------------------------
# 7. OVERDUE INVOICE AMOUNT ANALYSIS
# ------------------------------------------------

print("\n7. OVERDUE INVOICE ANALYSIS")

overdue_df = df[df["payment_status"] == "Overdue"].copy()

print("Total Overdue Invoices:", len(overdue_df))

print(
    "Total Overdue Invoice Amount:",
    overdue_df["total_amount"].sum()
)

print(
    "Average Overdue Invoice Amount:",
    overdue_df["total_amount"].mean()
)

overdue_currency = (
    overdue_df.groupby("currency")["total_amount"]
    .sum()
)

print("\nOverdue Amount by Currency:")
print(overdue_currency)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=overdue_currency.index,
    y=overdue_currency.values
)

plt.title("Overdue Invoice Amount by Currency")
plt.xlabel("Currency")
plt.ylabel("Total Overdue Amount")

plt.tight_layout()
plt.savefig("business_insights/overdue_invoice_analysis.png")
plt.close()

print("Overdue Analysis Graph Saved!")


# ------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------

print("\n" + "=" * 60)
print("BUSINESS INSIGHTS ANALYSIS COMPLETED!")
print("=" * 60)

print("\nTotal Invoices:", len(df))

print(
    "Total Invoice Amount:",
    df["total_amount"].sum()
)

print(
    "Total Overdue Invoices:",
    len(overdue_df)
)

print("\nAll graphs saved inside business_insights folder.")