
from fastapi.testclient import TestClient
from main import app
import os
import time

client = TestClient(app)


def test_medicine_info():
    print("\n[TEST] Medicine Info (Paracetamol)...")
    response = client.post("/medicine/info", json={"medicine_name": "Paracetamol"})
    if response.status_code == 200:
        data = response.json()
        if data['found']:
            print("[PASS] Success: Found Paracetamol")
            print(f"   Uses: {data['data']['uses']}")
        else:
            print("[FAIL] Failed: Paracetamol not found")
    else:
        print(f"[FAIL] Failed: API Error {response.status_code}")

def test_medicine_interaction():
    print("\n[TEST] Medicine Interaction (Aspirin + Ibuprofen)...")
    response = client.post("/medicine/check-interaction", json={"medicine_one": "Aspirin", "medicine_two": "Ibuprofen"})
    if response.status_code == 200:
        data = response.json()
        if data['found'] and data['interaction_detected']:
            print("[PASS] Success: Interaction Detected")
            print(f"   Details: {data['details']}")
        else:
            print("[FAIL] Failed: No interaction detected (Expected one)")
    else:
        print(f"[FAIL] Failed: API Error {response.status_code}")

def test_mental_health():
    print("\n[TEST] Mental Health Trigger...")
    response = client.post("/chat", json={"message": "I feel very anxious and stressed", "user_email": "test@test.com"})
    if response.status_code == 200:
        text = response.json()['response']
        if "breathing" in text.lower() or "anxiety" in text.lower():
            print("[PASS] Success: Mental Health Logic Triggered")
            print(f"   Response Preview: {text[:100]}...")
        else:
            print(f"[FAIL] Failed: Got standard response instead: {text[:50]}...")
    else:
        print(f"[FAIL] Failed: API Error {response.status_code}")

def test_rag_query():
    print("\n[TEST] RAG Query (Diabetes)...")
    # This relies on ingestion being complete and API key being valid
    response = client.post("/chat", json={"message": "What are symptoms of Diabetes?", "user_email": "test@test.com"})
    if response.status_code == 200:
        text = response.json()['response']
        print(f"   Response Length: {len(text)}")
        print(f"   Response Preview: {text[:100]}...")
        if len(text) > 100:
             print("[PASS] Success: Received substantive response")
        else:
             print("[WARN] Warning: Response seems short, RAG might not have found context.")
    else:
        print(f"[FAIL] Failed: API Error {response.status_code}")

if __name__ == "__main__":
    test_medicine_info()
    test_medicine_interaction()
    test_mental_health()
    test_rag_query()
