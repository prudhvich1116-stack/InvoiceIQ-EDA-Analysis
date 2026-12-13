import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("INVOICEIQ - OVERDUE RISK ANALYSIS")
print("=" * 60)

os.makedirs("overdue_risk", exist_ok=True)

# Load dataset
df = pd.read_csv("train_invoices_processed.csv")

print("\nDataset Loaded:", df.shape)

sns.set_theme(style="whitegrid")


# Function to calculate overdue rate

def calculate_overdue_rate(column):

    result = df.groupby(column).agg(
        total_invoices=("invoice_id", "count"),
        overdue_invoices=(
            "payment_status",
            lambda x: (x == "Overdue").sum()
        )
    )

    result["overdue_percentage"] = (
        result["overdue_invoices"] /
        result["total_invoices"] * 100
    )

    return result.sort_values(
        "overdue_percentage",
        ascending=False
    )


# 1. Currency-wise overdue risk

print("\n1. OVERDUE RISK BY CURRENCY")

currency_risk = calculate_overdue_rate("currency")

print(currency_risk)

currency_risk.to_csv(
    "overdue_risk/currency_overdue_risk.csv"
)


# 2. Payment method overdue risk

print("\n2. OVERDUE RISK BY PAYMENT METHOD")

payment_risk = calculate_overdue_rate("payment_method")

print(payment_risk)

payment_risk.to_csv(
    "overdue_risk/payment_method_overdue_risk.csv"
)


# 3. Product category overdue risk

print("\n3. OVERDUE RISK BY PRODUCT CATEGORY")

category_risk = calculate_overdue_rate("product_category")

print(category_risk)

category_risk.to_csv(
    "overdue_risk/category_overdue_risk.csv"
)


# 4. Customer country overdue risk

print("\n4. OVERDUE RISK BY CUSTOMER COUNTRY")

country_risk = calculate_overdue_rate("customer_country")

print(country_risk)

country_risk.to_csv(
    "overdue_risk/country_overdue_risk.csv"
)


# 5. Payment status by product category

print("\n5. PAYMENT STATUS BY PRODUCT CATEGORY")

status_category = pd.crosstab(
    df["product_category"],
    df["payment_status"]
)

print(status_category)

status_category.to_csv(
    "overdue_risk/payment_status_by_category.csv"
)


# Visualization function

def create_chart(data, title, filename):

    plt.figure(figsize=(12, 6))

    sns.barplot(
        x=data.values,
        y=data.index
    )

    plt.title(title)
    plt.xlabel("Overdue Percentage (%)")
    plt.ylabel("Category")

    plt.tight_layout()

    plt.savefig(
        "overdue_risk/" + filename
    )

    plt.close()


# Generate graphs

create_chart(
    currency_risk["overdue_percentage"],
    "Overdue Risk by Currency",
    "currency_overdue_risk.png"
)

create_chart(
    payment_risk["overdue_percentage"],
    "Overdue Risk by Payment Method",
    "payment_method_overdue_risk.png"
)

create_chart(
    category_risk["overdue_percentage"],
    "Overdue Risk by Product Category",
    "category_overdue_risk.png"
)

create_chart(
    country_risk["overdue_percentage"],
    "Overdue Risk by Customer Country",
    "country_overdue_risk.png"
)


print("\n" + "=" * 60)
print("OVERDUE RISK ANALYSIS COMPLETED!")
print("=" * 60)

print("\nReports and graphs saved in overdue_risk folder.")