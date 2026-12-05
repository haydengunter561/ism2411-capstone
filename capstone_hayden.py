
import pandas as pd
import matplotlib.pyplot as plt
import os

# ============================================================
# ISM2411 BUSINESS DATA ANALYSIS CAPSTONE
# Dataset: Small-Business Loan Portfolio
# Name: Hayden Gunter
# ============================================================


# ============================================================
# 1. LOAD DATA
# ============================================================

df = pd.read_csv("data/capstone_finance.csv")

print("ORIGINAL DATASET")
print("Original shape:", df.shape)
print(df.head())
print("\nOriginal data information:")
df.info()

print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nExact duplicate rows:")
print(df.duplicated().sum())


# ============================================================
# 2. CLEAN DATA
# ============================================================

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Remove exact duplicate records
df = df.drop_duplicates()

# Convert application dates into datetime format
# Invalid dates become missing values (NaT).
df["application_date"] = pd.to_datetime(
    df["application_date"],
    format="mixed",
    errors="coerce"
)

# Clean loan amounts by removing dollar signs and commas
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["loan_amount"] = pd.to_numeric(
    df["loan_amount"], errors="coerce"
)

# Clean profit values while preserving negative amounts
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["profit"] = pd.to_numeric(
    df["profit"], errors="coerce"
)

# Standardize industry names
df["industry"] = df["industry"].str.strip().str.title()

# Correct spelling inconsistencies
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# Replace missing regions with Unknown
df["region"] = df["region"].fillna("Unknown")

# Fill missing credit scores using the median
df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)

# Replace unusual employee placeholder values (9999)
# with missing values, then fill using the median.
df["employees"] = df["employees"].replace(
    9999, float("nan")
)

df["employees"] = df["employees"].fillna(
    df["employees"].median()
)


# ============================================================
# 3. CHECK CLEANING RESULTS
# ============================================================

print("\nCLEANING RESULTS")
print("Clean dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nUpdated data types:")
print(df.dtypes)

print("\nCleaned industry categories:")
print(df["industry"].value_counts())

print("\nCleaned dataset preview:")
print(df.head())

# Save cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned dataset saved to data/clean_data.csv")


# ============================================================
# 4. CREATE CHARTS
# ============================================================

# Make sure the charts folder exists
os.makedirs("charts", exist_ok=True)

# Chart 1: Number of loans by industry
industry_counts = df["industry"].value_counts()

plt.figure(figsize=(10, 6))
industry_counts.plot(kind="bar")
plt.title("Number of Loans by Industry")
plt.xlabel("Industry")
plt.ylabel("Number of Loans")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/loans_by_industry.png")
plt.close()


# Chart 2: Number of loans by status
status_counts = df["loan_status"].value_counts()

plt.figure(figsize=(8, 5))
status_counts.plot(kind="bar")
plt.title("Number of Loans by Status")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/loans_by_status.png")
plt.close()


# Chart 3: Distribution of loan amounts
plt.figure(figsize=(8, 5))
df["loan_amount"].dropna().plot(
    kind="hist",
    bins=20,
    edgecolor="black"
)
plt.title("Distribution of Loan Amounts")
plt.xlabel("Loan Amount ($)")
plt.ylabel("Number of Loans")
plt.tight_layout()
plt.savefig("charts/loan_amount_distribution.png")
plt.close()


# Chart 4: Profit distribution
plt.figure(figsize=(8, 5))
df["profit"].dropna().plot(
    kind="hist",
    bins=20,
    edgecolor="black"
)
plt.title("Distribution of Loan Profit")
plt.xlabel("Profit ($)")
plt.ylabel("Number of Loans")
plt.tight_layout()
plt.savefig("charts/profit_distribution.png")
plt.close()


# Chart 5: Average interest rate by industry
average_interest = df.groupby(
    "industry"
)["interest_rate"].mean().sort_values()

plt.figure(figsize=(10, 6))
average_interest.plot(kind="bar")
plt.title("Average Interest Rate by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Interest Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/average_interest_by_industry.png")
plt.close()


# ============================================================
# 5. FINAL CHECK
# ============================================================

print("\nCHARTS CREATED:")
print("- charts/loans_by_industry.png")
print("- charts/loans_by_status.png")
print("- charts/loan_amount_distribution.png")
print("- charts/profit_distribution.png")
print("- charts/average_interest_by_industry.png")

print("\nCAPSTONE DATA CLEANING AND CHARTS COMPLETE!")

# ============================================================
# 6. BUSINESS QUESTION ANALYSIS
# ============================================================

# Load the cleaned dataset
df = pd.read_csv("data/clean_data.csv")


# BUSINESS QUESTION 1:
# How does average loan profit differ across industries?

profit_by_industry = df.groupby(
    "industry"
)["profit"].mean().sort_values(ascending=False)

print("\nQUESTION 1: AVERAGE PROFIT BY INDUSTRY")
print(profit_by_industry)

plt.figure(figsize=(10, 6))
profit_by_industry.plot(kind="bar")
plt.title("Average Loan Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/average_profit_by_industry.png")
plt.close()


# BUSINESS QUESTION 2:
# Which industries have the most loans in default?

defaults_by_industry = df[
    df["loan_status"] == "Default"
].groupby("industry").size().sort_values(ascending=False)

print("\nQUESTION 2: DEFAULTED LOANS BY INDUSTRY")
print(defaults_by_industry)

plt.figure(figsize=(10, 6))
defaults_by_industry.plot(kind="bar")
plt.title("Number of Defaulted Loans by Industry")
plt.xlabel("Industry")
plt.ylabel("Number of Defaulted Loans")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/defaults_by_industry.png")
plt.close()


# BUSINESS QUESTION 3:
# How do average interest rates differ across industries?

interest_by_industry = df.groupby(
    "industry"
)["interest_rate"].mean().sort_values(ascending=False)

print("\nQUESTION 3: AVERAGE INTEREST RATE BY INDUSTRY")
print(interest_by_industry)

plt.figure(figsize=(10, 6))
interest_by_industry.plot(kind="bar")
plt.title("Average Interest Rate by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Interest Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/average_interest_by_industry_analysis.png")
plt.close()


print("\nBUSINESS QUESTION ANALYSIS COMPLETE!")
