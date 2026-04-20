import pandas as pd
from sqlalchemy import create_engine

# Load CSV file
df = pd.read_csv('customer_behaviour.csv')

# -----------------------------
# Clean column names
# -----------------------------
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})

print("Columns after cleaning:")
print(df.columns)

# -----------------------------
# Create age_group column
# -----------------------------
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']

# Convert age column to numeric
df['age'] = pd.to_numeric(df['age'], errors='coerce')

# Create age groups
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)

print("\nAge group sample:")
print(df[['age', 'age_group']].head(10))

# -----------------------------
# Create purchase_frequency_days column
# -----------------------------
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

print("\nPurchase frequency sample:")
print(df[['frequency_of_purchases', 'purchase_frequency_days']].head(10))

# -----------------------------
# Check duplicate information
# -----------------------------
print("\nChecking if discount_applied and promo_code_used are identical:")
print((df['discount_applied'] == df['promo_code_used']).all())

# Drop promo_code_used column
df = df.drop('promo_code_used', axis=1)

print("\nColumns after dropping promo_code_used:")
print(df.columns)

# -----------------------------
# MySQL Connection
# -----------------------------
username = "root"
password = "2004"
host = "localhost"
port = "3306"
database = "customer_behavior"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
)

# -----------------------------
# Upload DataFrame to MySQL
# -----------------------------
table_name = "customer"

df.to_sql(table_name, engine, if_exists="replace", index=False)

print("\nData uploaded successfully to MySQL table: customer")

# -----------------------------
# Verify uploaded data
# -----------------------------
sample_data = pd.read_sql("SELECT * FROM customer LIMIT 5;", engine)

print("\nSample data from MySQL:")
print(sample_data)