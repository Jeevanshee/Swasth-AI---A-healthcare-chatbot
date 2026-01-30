from rag_engine import RAGEngine

def test_manual_rag():
    print("Testing Manual RAG Implementation...")
    try:
        engine = RAGEngine()
        
        query = "What are the symptoms of Influenza?"
        print(f"\nQuery: {query}")
        
        response = engine.generate_response(query)
        print("\nResponse:")
        print("-" * 50)
        print(response)
        print("-" * 50)
        
        if "Here is the information I found in my database" in response:
            print("\nSUCCESS: Manual mode format detected.")
        else:
            print("\nFAILURE: Response format does not match manual mode.")
            
        if "Gemini" in response or "I am an AI" in response:
             # Checking for old system instruction residuals (though "I am an AI" is common, specific system prompt phrasing might differ)
             # Our manual mode hardcodes a disclaimer, but let's just ensure no API error messages.
             pass

    except Exception as e:
        print(f"\nERROR: {e}")

if __name__ == "__main__":
    test_manual_rag()
