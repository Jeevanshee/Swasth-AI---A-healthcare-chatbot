from rag_engine import RAGEngine

print("Initializing RAGEngine...")
engine = RAGEngine()

queries = [
    "I have a headache",
    "What is malaria?",
    "prevention of dengue"
]

print("-" * 50)
for q in queries:
    print(f"Query: {q}")
    response, suggestions = engine.generate_response(q)
    print("Response Start:")
    print(response[:300] + "...") # Print first 300 chars
    print("Suggestions:", suggestions)
    print("-" * 50)
