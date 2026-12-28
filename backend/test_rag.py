
from services.qdrant_service import search_similar_chunks
from services.llm_service import generate_financial_answer

question = "How many digital subscribers does Jio have?"

# Retrieve relevant document chunks
retrieved_chunks = search_similar_chunks(
    query=question,
    document_id="9d8dddcd-3d7a-4cec-9e5a-4209d28b9a6b",
    limit=5
)

# Generate an evidence-based answer
answer = generate_financial_answer(
    question=question,
    retrieved_chunks=retrieved_chunks
)

print("\nQuestion:")
print(question)

print("\nFinly's Answer:")
print(answer)
