
from rag_engine import RAGEngine
import sys

# Mocking print to avoid clutter if needed, or just let it print
print("--- Starting Reproduction Script ---")

try:
    engine = RAGEngine()
    
    test_queries = [
        "I have a headache",
        "What is diabetes?",
        "symptoms of flu",
        "prevention of heart attack",
        "my stomach hurts",
        "headache and nausea",
        "tell me about cancer"
    ]
    
    print("\n--- Testing Queries ---")
    for q in test_queries:
        print(f"\nQuery: '{q}'")
        
        # Access the search_database directly to see raw scores
        raw_results = engine.search_database(q)
        print(f"Raw Matches: {len(raw_results)}")
        if raw_results:
            for score, info in raw_results[:3]: # Show top 3
                print(f"  - {info['name']} (Score: {score})")
        
        # Test full generation
        response, suggestions = engine.generate_response(q)
        print(f"Response Preview: {response[:100]}...")
        print(f"Suggestions: {suggestions}")
        
except Exception as e:
    print(f"CRITICAL ERROR: {e}")
    import traceback
    traceback.print_exc()
