from backend.rag_engine import RAGEngine
import os

print("--- Testing LLM Integration ---")
# Force reload to ensure env var is picked up if run in same process, 
# but for separate process run it's fine.
engine = RAGEngine()

if engine.has_llm:
    print("SUCCESS: RAGEngine has_llm = True")
    response = engine.generate_response("What is Malaria?")
    print("Response Preview:")
    print(response[:200])
    
    if "**Based on my database:**" not in response and "Malaria" in response:
        print("\nVERDICT: Response looks like LLM generated (Natural Language).")
    else:
        print("\nVERDICT: Response might still be Manual or Fallback.")
else:
    print("FAILED: RAGEngine has_llm = False")
