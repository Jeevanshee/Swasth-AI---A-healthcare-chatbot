from rag_engine import RAGEngine

def test_genital_diseases():
    print("Initializing RAG Engine...")
    engine = RAGEngine()
    
    test_queries = [
        "What are the symptoms of Chlamydia?",
        "How is genital herpes treated?",
        "can men get yeast infections?", # Indirect query to check reasoning/retrieval
        "What is PID?",
        "symptoms of prostatitis"
    ]
    
    print("\nStarting Verification...\n")
    
    for query in test_queries:
        print(f"Query: {query}")
        try:
            response = engine.generate_response(query)
            # Safely print response for Windows console by stripping non-ascii
            safe_response = response.encode('ascii', errors='ignore').decode('ascii')
            print(f"Response snippet: {safe_response[:200]}...")
            print("-" * 50)
        except Exception as e:
            print(f"Error querying '{query}': {e}")

if __name__ == "__main__":
    test_genital_diseases()
