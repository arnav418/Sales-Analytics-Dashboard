import pandas as pd

def transform_data(products):
    df = pd.DataFrame(products)

    # Select important columns
    df = df[['id', 'title', 'price', 'stock', 'category']]

    # Feature engineering
    df['total_value'] = df['price'] * df['stock']

    return df

if __name__ == "__main__":
    from fetch_data import fetch_data
    
    raw_data = fetch_data()
    df = transform_data(raw_data)
    
    print(df.head())