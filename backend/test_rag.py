from backend.rag_engine import RAGEngine

def test():
    print("Initializing RAGEngine...")
    rag = RAGEngine()
    
    print("Querying: Kawasaki disease")
    response = rag.query_knowledge_base("Kawasaki disease")
    print(f"Response: {response}")
    
    gen_respons = rag.generate_response("What is Kawasaki disease?")
    print(f"Generated: {gen_respons}")

if __name__ == "__main__":
    test()
