from rag_engine import RAGEngine

def test_manual_rag_specific():
    print("Testing Manual RAG Specific Intent Logic...")
    engine = RAGEngine()
    
    test_cases = [
        ("symptoms of influenza", "Symptoms"),
        ("treatment for flu", "Treatments"),
        ("what type of disease is shingles", "Type"),
        ("tell me about asthma", "GENERAL")
    ]
    
    for query, expected_intent in test_cases:
        print(f"\nQUERY: '{query}'")
        print(f"EXPECTED INTENT: {expected_intent}")
        response = engine.generate_response(query)
        print("RESPONSE SNIPPET:")
        print("-" * 20)
        
        # Check output content
        lines = response.split('\n')
        has_symptoms = any("Symptoms" in line for line in lines)
        has_treatments = any("Treatments" in line for line in lines)
        has_causes = any("Causes" in line for line in lines)
        
        print(response) # Print full response for debugging
        print("-" * 20)

        if expected_intent == "Symptoms":
            if has_symptoms and not has_treatments:
                print("✓ PASS: Only Symptoms shown")
            else:
                print("❌ FAIL: Content mismatch (Should have symptoms, no treatments)")
                
        elif expected_intent == "Treatments":
            if has_treatments and not has_symptoms:
                print("✓ PASS: Only Treatments shown")
            else:
                print("❌ FAIL: Content mismatch (Should have treatments, no symptoms)")

        elif expected_intent == "Type":
            if "Type:" in response and not has_symptoms:
                 print("✓ PASS: Type shown, no other sections")
            else:
                 print("❌ FAIL: Type check failed")

        elif expected_intent == "GENERAL":
            if has_symptoms and has_treatments and has_causes:
                print("✓ PASS: Full content shown")
            else:
                print("❌ FAIL: Incomplete content for general query")

if __name__ == "__main__":
    test_manual_rag_specific()
