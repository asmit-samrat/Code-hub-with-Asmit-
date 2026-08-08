import pandas as pd
import matplotlib.pyplot as plt

RAW_FILE = "data/raw_sales_data.csv"
CLEAN_FILE = "data/cleaned_sales_data.csv"

df = pd.read_csv(RAW_FILE)
print("Raw shape:", df.shape)

# 1. Remove duplicate rows
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates().reset_index(drop=True)

# 2. Convert date
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# 3. Handle missing categorical values with mode
for col in ["Region", "Payment_Method", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# 4. Handle missing numeric values with median
for col in ["Unit_Price", "Discount", "Quantity", "Sales"]:
    df[col] = df[col].fillna(df[col].median())

# 5. Handle outliers using IQR capping
for col in ["Quantity", "Unit_Price", "Discount", "Sales"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    df[col] = df[col].clip(lower, upper)

# 6. Feature engineering
df["Month"] = df["Order_Date"].dt.strftime("%b")
df["Month_Num"] = df["Order_Date"].dt.month
df["Revenue"] = df["Sales"]
df["Discount_%"] = df["Discount"] * 100

df.to_csv(CLEAN_FILE, index=False)

# 7. Example visualization
monthly = df.groupby(["Month_Num","Month"], as_index=False)["Sales"].sum().sort_values("Month_Num")
plt.figure(figsize=(10,5))
plt.plot(monthly["Month"], monthly["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("Cleaning completed successfully.")
print("Cleaned shape:", df.shape)
print("Remaining missing values:", df.isna().sum().sum())
