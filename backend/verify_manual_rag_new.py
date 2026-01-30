
from rag_engine import RAGEngine

def test_manual_rag():
    print("Testing Manual RAG Engine...")
    engine = RAGEngine()
    
    # Test 1: Direct Match (New Disease)
    response = engine.generate_response("What is measles?")
    print(f"\nQuery: What is measles?\nResponse length: {len(response)}")
    assert "Measles" in response, "Should find Measles (new disease)"
    assert "Treatments:" not in response, "Should NOT show Treatments"
    assert "Causes:" in response, "Should have Causes"
    assert "Prevention:" in response, "Should have Prevention"
    
    # Test 2: Symptom Match
    response = engine.generate_response("I have these symptoms: headache and light sensitivity")
    assert "I understand that noticing symptoms" in response, "Should have symptom empathy"
    print(f"\nQuery: Headache and light sensitivity\nResponse length: {len(response)}")
    assert "Migraine" in response or "Hypertension" in response, "Should find Migraine or hypertension"
    
    # Test 3: Intent match
    response = engine.generate_response("preventions for flu")
    print(f"\nQuery: preventions for flu\nResponse length: {len(response)}")
    assert "Treatments:" not in response, "Should NOT show treatments"
    assert "Influenza" in response, "Should identify flu"
    
    print("\nAll tests passed!")

if __name__ == "__main__":
    test_manual_rag()
