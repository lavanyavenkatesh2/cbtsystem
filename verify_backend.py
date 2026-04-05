import requests
import json
import time

url = "http://localhost:8000/api/debug/system"

print(f"Connecting to {url}...")
for i in range(5):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("Successfully connected to the backend!")
            print(json.dumps(response.json(), indent=2))
            break
        else:
            print(f"Received status code {response.status_code}: {response.text}")
    except Exception as e:
        print(f"Attempt {i+1}: Could not connect to server. It might still be starting up... ({e})")
    
    time.sleep(10)
