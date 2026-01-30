import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-1.5-flash')

try:
    print("Attempting to generate content...")
    response = model.generate_content("Hello, can you hear me?")
    print("Success:")
    print(response.text)
except Exception as e:
    print("Failed:")
    print(e)
    
print("\nAttempting with 'models/' prefix...")
model_v2 = genai.GenerativeModel('models/gemini-1.5-flash')
try:
    response = model_v2.generate_content("Hello?")
    print("Success (prefix):")
    print(response.text)
except Exception as e:
    print("Failed (prefix):")
    print(e)
