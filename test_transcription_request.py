import requests
import json
import os

url = "http://localhost:8000/api/speech-to-text"
file_path = "test.wav"

if not os.path.exists(file_path):
    print(f"Error: {file_path} not found")
    exit(1)

try:
    with open(file_path, "rb") as f:
        files = {"file": ("test.wav", f, "audio/wav")}
        response = requests.post(url, files=files)
    
    print(f"Status Code: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)

except Exception as e:
    print(f"Request failed: {e}")
