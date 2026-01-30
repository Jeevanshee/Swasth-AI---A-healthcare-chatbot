import requests
import json

url = "http://localhost:8000/chat"
payload = {
    "message": "Hello, this is a test.",
    "user_email": "test@debug.com"
}
headers = {'Content-Type': 'application/json'}

try:
    print(f"Sending request to {url}...")
    response = requests.post(url, json=payload, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    print("Response JSON:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"FAILED: {e}")
