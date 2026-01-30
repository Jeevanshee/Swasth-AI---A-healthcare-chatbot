from rag_engine import RAGEngine

def test_spelling():
    print("Initialize Engine...")
    engine = RAGEngine()
    
    test_cases = [
        "tell me about diabtes",
        "what are symptoms of astma?",
        "prevent fluu"
    ]
    
    print("\n--- Starting Spelling Correction Test ---")
    for query in test_cases:
        print(f"\nQuery: {query}")
        response = engine.generate_response(query)
        print("Response Snippet:")
        print(response[:200] + "...")
        
        if "assumed you meant" in response or "Diabetes" in response or "Asthma" in response or "Flu" in response:
            print("✅ Correction seems to have worked.")
        else:
            print("❌ Correction failed.")

if __name__ == "__main__":
    test_spelling()
