
from rag_engine import RAGEngine
from symptom_checker import SymptomChecker

def verify_missing_data():
    print("Initializing Engines...")
    rag = RAGEngine()
    checker = SymptomChecker()
    
    # Test 1: Chat about Yeast Infection
    print("\nTest 1: Chat about Yeast Infection")
    query = "tell me about yeast infection"
    response = rag.generate_response(query)
    safe_response = response.encode('ascii', errors='ignore').decode('ascii')
    print(f"Response: {safe_response[:200]}...")
    
    # Test 2: Symptom Check for "itchy vagina"
    print("\nTest 2: Symptom Check for 'itchy vagina'")
    symptoms = ["itchy vagina", "vaginal itching"]
    result = checker.check_symptoms(symptoms)
    
    print(f"Advice: {result['advice']}")
    print("Possible Conditions:")
    for condition in result['possible_conditions']:
        print(f"- {condition}")

if __name__ == "__main__":
    verify_missing_data()
