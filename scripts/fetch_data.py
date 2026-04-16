import requests
import json

def fetch_data():
    url = "https://dummyjson.com/products"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        return data['products']
    else:
        print("API Error:", response.status_code)
        return []

if __name__ == "__main__":
    data = fetch_data()
    print(data[:2])  # Preview