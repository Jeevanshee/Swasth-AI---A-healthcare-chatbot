import requests
import json

url = "http://localhost:8000/chat"
payload = {"message": "How do I treat a bad migraine?", "user_email": "test@user.com"}
headers = {"Content-Type": "application/json"}

try:
    print("Sending request to LLM-powered Chatbot...")
    response = requests.post(url, json=payload, headers=headers)
    print("Status Code:", response.status_code)
    data = response.json()
    print("Response:\n", data.get("response"))
except Exception as e:
    print("Error:", e)
