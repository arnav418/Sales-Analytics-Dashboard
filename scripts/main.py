from fetch_data import fetch_data
from transform_data import transform_data
from load_data import load_to_mysql

def run_pipeline():
    print("Fetching data...")
    data = fetch_data()

    print("Transforming data...")
    df = transform_data(data)

    print("Loading to MySQL...")
    load_to_mysql(df)

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()