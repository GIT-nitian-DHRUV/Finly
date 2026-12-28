from services.qdrant_service import (check_qdrant_connection,get_qdrant_client,COLLECTION_NAME)

from services.qdrant_service import create_collection,store_document_chunk, search_similar_chunks

if check_qdrant_connection():
    print("Qdrant connection successful")
else:
    print("Qdrant connection failed")

create_collection()

client = get_qdrant_client()

info = client.get_collection(COLLECTION_NAME)

print("Collection:", COLLECTION_NAME)
print("Status:", info.status)
print("Vector configuration:", info.config.params.vectors)
print("Points count:", info.points_count)

sample_text = """
The company reported annual revenue of 500 crore rupees.
Its operating profit increased by 15 percent compared
to the previous financial year.
"""
point_id = store_document_chunk(
    text = sample_text,
    file_name = "sample_annual_report.pdf",
    document_id = "doc_001",
    chunk_index = 0
)

print(f"Document chunk stored successfully with point ID: {point_id}")
print("Vector inserted successfully!")
print("Point ID:", point_id)

query = "How much revenue did the company generate?"

results = search_similar_chunks(query, limit=5)

print("\nSearch results for query:", query)
print("\nRelevant chunks:\n")

for result in results:
    print("Point ID:", result.id)
    print("Similarity Score:", result.score)
    print("Filename:", result.payload.get("filename"))
    print("Chunk Index:", result.payload.get("chunk_index"))
    print("Text:", result.payload.get("text"))
    print("-" * 60)