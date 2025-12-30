import requests
import json
import random # Library untuk angka acak

# URL endpoint MLflow
url = 'http://127.0.0.1:8000/predict'

# Menghasilkan data random
discount = round(random.uniform(5.0, 50.0), 2)      
duration = round(random.uniform(1.0, 120.0), 1)      
pages = random.randint(1, 30)                        
delivery = random.randint(1, 14)                     

# Masukkan ke dalam struktur data
data = {
    "dataframe_split": {
        "columns": [
            "Discount_Amount", 
            "Session_Duration_Minutes", 
            "Pages_Viewed", 
            "Delivery_Time_Days",
        ],
        "data": [[discount, duration, pages, delivery]]
    }
}

# Kirim request
headers = {'Content-Type': 'application/json'}
try:
    response = requests.post(url, data=json.dumps(data), headers=headers)
    
    print(f"Data Input: {data['dataframe_split']['data']}")
    print(f"Predictions: {response.json()}")
except Exception as e:
    print(f"Error: {e}")