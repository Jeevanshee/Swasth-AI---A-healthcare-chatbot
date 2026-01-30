from rag_engine import RAGEngine
import sys

def test_rag():
    print("Initializing RAG Engine...")
    try:
        rag = RAGEngine()
    except Exception as e:
        print(f"Failed to initialize RAG Engine: {e}")
        sys.exit(1)

    query = "excessive thirst and frequent urination"
    print(f"\nTesting Query: '{query}'")
    
    results = rag.search_database(query)
    
    if results:
        print(f"\nFound {len(results)} matches:")
        for score, disease in results:
            print(f"- {disease['name']} (Score: {score:.2f})")
            
        # Check if Diabetes is the top result (expected for these symptoms)
        top_result = results[0][1]['name']
        if "Diabetes" in top_result:
            print("\n[SUCCESS] Vector Search is working correctly! 'Diabetes' was the top result.")
        else:
            print(f"\n[WARNING] 'Diabetes' was expected but top result was '{top_result}'.")
    else:
        print("\n[FAILURE] No results returned. Check if the Vector Index is active in Atlas.")

if __name__ == "__main__":
    test_rag()
