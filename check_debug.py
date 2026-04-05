import requests
import json

try:
    response = requests.get("http://localhost:8000/api/debug/system")
    with open("debug_output_utf8.json", "w", encoding="utf-8") as f:
        json.dump(response.json(), f, indent=2)
    print("Output written to debug_output_utf8.json")
except Exception as e:
    print(f"Error: {e}")
