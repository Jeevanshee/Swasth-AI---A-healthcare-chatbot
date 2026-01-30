from backend.rag_engine import RAGEngine

print("Initializing RAGEngine...")
engine = RAGEngine()

query = "Malaria"
print(f"Querying for: {query}")
response = engine.generate_response(query)
print("Response:")
print(response)
