import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000/api"
USER_ID = "test_user_verify_v3"

def test_flow():
    print("1. Creating Session...")
    resp = requests.post(f"{BASE_URL}/session?user_id={USER_ID}")
    session = resp.json()
    session_id = session['id']
    print(f"Session Created: {session_id}")

    # Flow: Greeting -> BIO_NAME -> BIO_AGE -> SITUATION
    
    print("\n2. Sending Name...")
    resp = requests.post(f"{BASE_URL}/chat", json={
        "session_id": session_id,
        "content": "Ramalakshmi",
        "sender": "user",
        "lang": "en"
    })
    bot_msg = resp.json()
    print(f"Bot: {bot_msg['content']}")
    print(f"Next State: {bot_msg['session_status']}")

    print("\n3. Sending Age...")
    resp = requests.post(f"{BASE_URL}/chat", json={
        "session_id": session_id,
        "content": "25",
        "sender": "user",
        "lang": "en"
    })
    bot_msg = resp.json()
    print(f"Bot: {bot_msg['content']}")
    print(f"Next State: {bot_msg['session_status']}")

    print("\n4. Sending Situation...")
    resp = requests.post(f"{BASE_URL}/chat", json={
        "session_id": session_id,
        "content": "I feel stressed at work",
        "sender": "user",
        "lang": "en"
    })
    bot_msg = resp.json()
    print(f"Bot: {bot_msg['content']}")
    print(f"Next State: {bot_msg['session_status']}")

    print("\n5. Getting Report...")
    resp = requests.get(f"{BASE_URL}/session/{session_id}/report")
    report = resp.json()
    print(f"Report JSON: {json.dumps(report, indent=2)}")
    print(f"Patient Name: {report.get('patient_name')}")
    print(f"Patient Age: {report.get('patient_age')}")

    assert report.get('patient_name') == "Ramalakshmi", f"Expected Ramalakshmi, got {report.get('patient_name')}"
    assert report.get('patient_age') == 25, f"Expected 25, got {report.get('patient_age')}"
    print("\n✅ Verification Successful!")

if __name__ == "__main__":
    try:
        test_flow()
    except Exception as e:
        print(f"❌ Verification Failed: {e}")
