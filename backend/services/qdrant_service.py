from qdrant_client.models import Distance,VectorParams,PointStruct,SearchParams,Filter, FieldCondition, MatchValue
from qdrant_client import QdrantClient
from uuid import uuid4
from services.embedding_service import generate_embedding

QDRANT_URL = "http://localhost:6333"

COLLECTION_NAME = "finly_documents"

client = QdrantClient(url=QDRANT_URL)

def get_qdrant_client():
    return client

def check_qdrant_connection():
    try:
        client.get_collections()
        return True
    except Exception as e:
        print(f"Qdrant connection failed: {e}")
        return False

def create_collection():
    if client.collection_exists(COLLECTION_NAME):
        print(f"Collection '{COLLECTION_NAME}' already exists.")
        return 

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
          size = 768,
          distance = Distance.COSINE     
        )
      )
    print(f"Collection '{COLLECTION_NAME}' created successfully.")

def store_document_chunk(
  text: str,
  file_name: str,
  document_id: str,     
  chunk_index: int 
):
    if not text or not text.strip():
        raise ValueError("Text cannot be empty or whitespace.")

    vector = generate_embedding(text)

    point = PointStruct(
        id = str(uuid4()),
        vector = vector,  
        payload = {
            "document_id": document_id,
            "file_name": file_name,
            "chunk_index": chunk_index,
            "text": text
        }
    )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[point]
    )

    return point.id

def search_similar_chunks(query: str,document_id: str, limit: int = 5):
    if not query or not query.strip():
        raise ValueError("search query cannot be empty")

    if not document_id or not document_id.strip():
        raise ValueError("document_id cannot be empty")

    query_vector = generate_embedding(query)

    document_filter = Filter(
        must = [
            FieldCondition(
                key = "document_id",
                match = MatchValue(value = document_id)   
            )
        ]
    )
    results = client.query_points(
        collection_name = COLLECTION_NAME,
        query = query_vector,
        query_filter = document_filter,
        limit = limit,
        with_payload = True
    )

    return results.points