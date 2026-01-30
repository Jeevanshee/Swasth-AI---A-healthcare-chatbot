from rag_engine import RAGEngine
import sys

def verify_new():
    print("Initializing RAG Engine...")
    try:
        rag = RAGEngine()
    except Exception as e:
        print(f"Failed to initialize: {e}")
        return

    # Psoriasis is one of the new ones
    query = "red patches skin silvery scales itching"
    print(f"\nTesting Query for New Disease: '{query}'")
    
    results = rag.search_database(query)
    
    found = False
    for score, disease in results:
        print(f"- {disease['name']} (Score: {score:.2f})")
        if "Psoriasis" in disease['name']:
            found = True
            
    if found:
        print("\n[SUCCESS] Found newly added disease 'Psoriasis'!")
    else:
        print("\n[FAILURE] Did not find 'Psoriasis'. Ingestion might not be complete or effective.")

if __name__ == "__main__":
    verify_new()
