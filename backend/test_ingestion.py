
from ingestion.chunker import chunk_text
from services.embedding_service import generate_embedding

sample_text = """
Finly is an AI-powered investor intelligence platform.
It analyzes financial documents using retrieval augmented generation.
The platform uses Qdrant for vector storage and Ollama for local language models.
"""

chunks = chunk_text(
    sample_text,
    chunk_size=100,
    chunk_overlap=20
)
vector = generate_embedding(sample_text)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
    print(f"\nChunk {i} embedding:", vector)
    print(f"\nChunk {i} embedding dimensions:", len(vector))

