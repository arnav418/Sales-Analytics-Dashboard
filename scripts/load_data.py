import requests
import pandas as pd
import pymysql
from data_validation import validate_data

# 1. Fetch Data from API
def fetch_data():
    url = "https://dummyjson.com/products"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        return data['products']
    else:
        print("API Error")
        return []

# 2. Transform Data
def transform_data(products):
    df = pd.DataFrame(products)

    df = df[['id', 'title', 'price', 'stock', 'category']]
    df['total_value'] = df['price'] * df['stock']

    return df

# 3. Load into MySQL
def load_to_mysql(df):
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="arnav123",
        database="sales_db",
        port=3306
    )

    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO sales (id, title, price, stock, category, total_value)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                price=VALUES(price),
                stock=VALUES(stock),
                total_value=VALUES(total_value)
        """, tuple(row))

    conn.commit()
    conn.close()

# MAIN FUNCTION
def run_pipeline():
    print("Fetching data...")
    data = fetch_data()

    print("Transforming data...")
    df = transform_data(data)

    df = validate_data(df)

    print("Loading into MySQL...")
    load_to_mysql(df)

    print("✅ Data inserted successfully!")

if __name__ == "__main__":
    run_pipeline()