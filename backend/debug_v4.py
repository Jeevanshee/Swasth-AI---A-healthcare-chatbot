import requests
import json

BASE_URL = "http://localhost:8000"
USER_EMAIL = "test@user.com"

def test_precision():
    print("--- Testing Precision (Malaria Query) ---")
    try:
        # 1. Send Chat
        payload = {"message": "Malaria", "user_email": USER_EMAIL}
        r = requests.post(f"{BASE_URL}/chat", json=payload)
        response = r.json().get("response", "")
        
        print(f"Response Length: {len(response)}")
        
        # Check if Dengue is mentioned (It shouldn't be if precision is strict)
        if "Dengue" in response and "Malaria" in response:
             print("WARNING: Response contains BOTH Malaria and Dengue. Precision fix might be weak.")
        elif "Malaria" in response:
             print("SUCCESS: Response focuses on Malaria.")
        else:
             print("FAIL: Response doesn't seem to mention Malaria.")
             
        # Print snippet
        print(f"Snippet: {response[:100]}...")
        
    except Exception as e:
        print(f"Chat Test Failed: {e}")

def test_clear_history():
    print("\n--- Testing Clear History ---")
    try:
        # 1. Check History (Should have the message we just sent)
        r = requests.get(f"{BASE_URL}/history/{USER_EMAIL}")
        hist = r.json()
        print(f"History before clear: {len(hist)} items")
        
        # 2. Clear History
        r = requests.delete(f"{BASE_URL}/history/{USER_EMAIL}")
        print(f"Clear Status: {r.status_code} {r.json()}")
        
        # 3. Check History Again (Should be empty)
        r = requests.get(f"{BASE_URL}/history/{USER_EMAIL}")
        hist = r.json()
        print(f"History after clear: {len(hist)} items")
        
        if len(hist) == 0:
            print("SUCCESS: History cleared.")
        else:
            print("FAIL: History NOT cleared.")
            
    except Exception as e:
        print(f"History Test Failed: {e}")

if __name__ == "__main__":
    test_precision()
    test_clear_history()
