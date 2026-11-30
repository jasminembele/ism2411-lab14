# Self Assessment Questions:
# 1. Dropping data feels the most ambigious to me because removing reocrds permanetly gets rid of information. I would want to know why the values are missing and if missing rows are in a specific region or store before choosing to drop it.
# 2. I think they would understand as it shows what the code does in understandable terms and concepts.
# 3. I expected issues with $ signs and values that are missing, but when I ran it I saw negative revenue values, which were returns/refunds, not data errors, and placeholder entries where the mean was pulled above the median from the qunatity_sold being 9,999, possibly resulting in highly skewed analysis if forgetton to take care of.

import pandas as pd
df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum()) # Unit price is stored as a string instead of float, order date is stored as a string, and there is no revenue column to help analyze data.

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(list(df.columns))

print("Shape before:", df.shape)
df = df.dropna(subset=['order_id', 'order_date']) # Transaction with no order id or date can't be tracked uniquely. You can't track what it is or when it was ordered.
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean()) # Keeps valid sales records
print("Shape after:", df.shape)
print("Remaining missing values:", df.isnull().sum())

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates converted:", df["order_date"].isna().sum())
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(".dtypes:")
print(df.dtypes)


print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after:", df.shape)

print("Before dropping placeholders:")
print(df.describe())
# Negative mininum revenue: represents returns/refunds to customers so they need to be kept in the data set
# Abssurdly high max qunatity sold: It's a manual placeholder or default code, not actual retail purchases.
df = df[df["quantity_sold"] != 9999]
print("After dropping placeholders:")
print(df.describe())

df.to_csv("data/clean_sales.csv", index=False)
df_reloaded = pd.read_csv("data/clean_sales.csv")
print("Reloaded w/o parse dates:")
df_reloaded.info()
print("Cleaned info:")
df_clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df_clean.info()