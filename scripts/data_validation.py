import pandas as pd

def validate_data(df):
    print("🔍 Running data validation...")

    # Check null values
    nulls = df.isnull().sum().sum()
    if nulls > 0:
        print(f"⚠️ Found {nulls} null values")

    # Check duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"⚠️ Found {duplicates} duplicate rows")

    # Basic validation
    if (df['price'] < 0).any():
        print("❌ Negative price detected")

    if (df['stock'] < 0).any():
        print("❌ Negative stock detected")

    print("✅ Data validation completed")

    return df