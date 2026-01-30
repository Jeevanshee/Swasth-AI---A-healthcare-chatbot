"""
Ingest disease database into MongoDB Atlas Vector Search
"""
import os
import pymongo
from dotenv import load_dotenv
from disease_database import DISEASE_DATABASE, format_disease_response
from sentence_transformers import SentenceTransformer

# Load environment variables
load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
if not MONGODB_URI:
    raise ValueError("MONGODB_URI not found in .env file")

def ingest_data():
    print("Connecting to MongoDB Atlas...")
    client = pymongo.MongoClient(MONGODB_URI)
    db = client["healthcare_db"]
    collection = db["medical_knowledge"]

    # Optional: Delete existing data to start fresh
    # collection.delete_many({}) 
    # print("Cleared existing data.")

    # Initialize embedding model
    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    documents = []
    
    print(f"Processing {len(DISEASE_DATABASE)} diseases...")
    
    for disease_key, disease_info in DISEASE_DATABASE.items():
        # Format the disease information for embedding context
        formatted_text = format_disease_response(disease_info)
        
        # Generate embedding
        embedding = model.encode(formatted_text).tolist()
        
        doc = {
            "disease_key": disease_key,
            "text": formatted_text,
            "name": disease_info["name"],
            "type": disease_info["type"],
            "source": disease_info.get("source", "Standard Medical Data"),
            "symptoms": disease_info.get("symptoms", []),
            "embedding": embedding
        }
        documents.append(doc)

    # Insert into MongoDB
    if documents:
        try:
            # Check for duplicates or upsert based on disease_key if needed
            # For simplicity, we'll delete matching keys first or just use insert_many 
            # (assuming fresh start or handling duplicates)
            
            # Here we will use replace_one to allow updates
            print("Upserting documents...")
            for doc in documents:
                collection.replace_one(
                    {"disease_key": doc["disease_key"]},
                    doc,
                    upsert=True
                )
            
            print(f"[SUCCESS] Successfully ingested {len(documents)} diseases into MongoDB")
            print(f"Database: healthcare_db")
            print(f"Collection: medical_knowledge")
            
        except Exception as e:
            print(f"Error inserting documents: {e}")
    else:
        print("No documents to ingest.")

if __name__ == "__main__":
    ingest_data()
