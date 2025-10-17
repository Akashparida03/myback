import os
from qdrant_client import QdrantClient, models
from dotenv import load_dotenv

load_dotenv()

COLLECTION_NAME=os.getenv("CNAME")
API=os.getenv("API")
URL=os.getenv("URL")

qdrant_client = QdrantClient(
    url=URL, 
    api_key=API,
)

def initialize_qdrant_collection():
    """Safely create collection if it doesn’t exist."""
    try:
        qdrant_client.get_collection(
            collection_name=COLLECTION_NAME,
            
        )
        print(f"✅ Qdrant collection '{COLLECTION_NAME}' is ready.")
    except Exception as e:
        print(f"❌ Could not initialize Qdrant collection: {e}")