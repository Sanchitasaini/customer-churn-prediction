import pandas as pd

# Load dataset
df = pd.read_csv("data/churn.csv")

print("Original Shape:")
print(df.shape)

# Remove customerID column
df.drop("customerID", axis=1, inplace=True)

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Remove missing values
df.dropna(inplace=True)

print("\nCleaned Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv(
    "data/cleaned.csv",
    index=False
)

print("\ncleaned.csv created successfully")