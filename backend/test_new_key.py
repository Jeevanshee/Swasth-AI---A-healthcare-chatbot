import google.generativeai as genai
import os

# New Key provided by user
API_KEY = "AIzaSyCgH39Jg4-bV7lZNrfDVcoupxBZRGJ4b7A"

def test_key():
    print(f"Testing API Key: {API_KEY[:10]}...")
    genai.configure(api_key=API_KEY)
    
    try:
        model = genai.GenerativeModel('gemini-flash-latest')
        response = model.generate_content("Hello, are you active?")
        print(f"SUCCESS: {response.text}")
        return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False

if __name__ == "__main__":
    test_key()
