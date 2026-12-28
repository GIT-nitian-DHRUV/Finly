
# from services.embedding_service import generate_embedding


# text = "Finly is an AI-powered investor intelligence platform."

# vector = generate_embedding(text)

# print("Embedding generated successfully")
# print("Vector dimensions:", len(vector))
# print("First five values:", vector[:5])
# print("Last five values:", vector)

"""from ingestion.ingestion_service import ingest_pdf

pdfPath = "C:/Users/DHRUV/OneDrive/Documents/Finly/backend/uploads/RIL_IAR 2026-1-3.pdf"

result =ingest_pdf(pdfPath)

print("\nPDF ingestion completed successfully!")
print("Document ID:", result["document_id"])
print("File Name:", result["file_name"])
print("Total Chunks:", result["total_chunks"])
print("Stored Points:", result["stored_points"])
print("Point IDs:", result["point_ids"])
"""


from services.qdrant_service import search_similar_chunks

DOCUMENT_ID = "9d8dddcd-3d7a-4cec-9e5a-4209d28b9a6b"

query = "What was Reliance Industries' financial performance?"

results = search_similar_chunks(
    query=query,
    document_id=DOCUMENT_ID,
    limit=5
)

print("\nQuery:", query)
print("\nRelevant chunks:\n")

for result in results:
    print("Score:", result.score)
    print("File:", result.payload.get("file_name"))
    print("Chunk:", result.payload.get("chunk_index"))
    print("Text:", result.payload.get("text"))
    print("-" * 60)
