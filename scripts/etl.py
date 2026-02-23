import pandas as pd

# -------------------------------
# STEP 1: Load Raw Dataset
# -------------------------------

df = pd.read_csv("../data/raw/bank_churn_raw.csv")

print("Raw Data Loaded Successfully")
print(df.head())


# -------------------------------
# STEP 2: Basic Cleaning
# -------------------------------

# Drop unused column
if "customer_id" in df.columns:
    df.drop(columns=["customer_id"], inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values (numeric columns)
df.fillna(df.median(numeric_only=True), inplace=True)


# -------------------------------
# STEP 3: Feature Engineering
# -------------------------------

# Create Age Group
df["Age_Group"] = pd.cut(
    df["age"],
    bins=[18, 30, 45, 60, 100],
    labels=["Young", "Mid-Age", "Senior", "Elder"]
)

# Create Balance Category
df["Balance_Category"] = pd.cut(
    df["balance"],
    bins=3,
    labels=["Low", "Medium", "High"]
)

# Create Activity Status Label
df["Activity_Status"] = df["active_member"].apply(
    lambda x: "Active" if x == 1 else "Inactive"
)

# Create Churn Status Label
df["Churn_Status"] = df["churn"].apply(
    lambda x: "Churned" if x == 1 else "Retained"
)


# -------------------------------
# STEP 4: Save Cleaned Dataset
# -------------------------------

df.to_csv("../data/processed/cleaned_churn_data.csv", index=False)

print("ETL Process Completed Successfully")
print("Cleaned file saved in data/processed/")