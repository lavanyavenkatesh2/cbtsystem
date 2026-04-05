import requests
import json

base_url = "http://localhost:8000/api"

def test_tamil_chat():
    # 1. Create a session
    print("Creating session...")
    resp = requests.post(f"{base_url}/session?user_id=test_tamil_user")
    session_id = resp.json()["id"]
    print(f"Session ID: {session_id}")

    # 2. Send a message in Tamil
    print("\nSending 'வணக்கம்' (Hello) in Tamil...")
    payload = {
        "session_id": session_id,
        "content": "வணக்கம்",
        "sender": "user",
        "lang": "ta"
    }
    resp = requests.post(f"{base_url}/chat", json=payload)
    data = resp.json()
    
    print("Response Content:")
    print(data["content"])
    
    # Check if the response contains Tamil characters
    # Tamil range is 0B80–0BFF
    has_tamil = any('\u0b80' <= char <= '\u0bff' for char in data["content"])
    if has_tamil:
        print("\n✅ Verification SUCCESS: Response contains Tamil text.")
    else:
        print("\n❌ Verification FAILED: Response does NOT contain Tamil text.")

if __name__ == "__main__":
    try:
        test_tamil_chat()
    except Exception as e:
        print(f"Error during verification: {e}")
