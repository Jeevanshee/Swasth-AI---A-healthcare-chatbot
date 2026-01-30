
import json
import os
import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer

# Paths
DATA_FILE = os.path.join(os.path.dirname(__file__), "medical_data.json")
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db_new")

def ingest_docs():
    print("Initializing ChromaDB...")
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    
    # Use a lightweight functional embedding model
    print("Loading embedding model...")
    sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    
    collection = client.get_or_create_collection(
        name="medical_knowledge",
        embedding_function=sentence_transformer_ef
    )

    # Load Data
    print(f"Loading data from {DATA_FILE}...")
    with open(DATA_FILE, 'r') as f:
        diseases = json.load(f)

    ids = []
    documents = []
    metadatas = []

    print(f"Processing {len(diseases)} diseases...")
    for i, disease in enumerate(diseases):
        # Prepare document text - combine fields for better context
        text = disease.get('text', '')
        if not text:
             # Fallback if text field is missing but we have name/desc
             text = f"Disease: {disease.get('name', 'Unknown')}\n{disease.get('description', '')}"
        
        # Add symptoms to text for better matching
        symptoms = disease.get('symptoms', [])
        if isinstance(symptoms, list):
             text += "\nSymptoms: " + ", ".join(symptoms)
        
        documents.append(text)
        ids.append(f"disease_{i}")
        metadatas.append({"name": disease.get('name', 'Unknown')})

    # Add to Chroma (in batches if needed, but 200 is small)
    if documents:
        print(f"Upserting {len(documents)} documents...")
        collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
    
    print(f"Ingestion complete. Collection count: {collection.count()}")

if __name__ == "__main__":
    ingest_docs()
