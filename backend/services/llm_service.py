import ollama

MODEL_NAME = "qwen2.5:3b"

def generate_financial_answer(
    question: str,
    retrieved_chunks: list
) -> str:
    """
    Generate an evidence-based financial answer
    using retrieved document chunks and Qwen2.5 3B.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        return "I could not find relevant information in the uploaded documents."

    # Build context from retrieved Qdrant chunks
    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        payload = chunk.payload

        context_parts.append(
            f"""
            Source {index}:
            File: {payload.get('file_name', 'Unknown')}
            Chunk: {payload.get('chunk_index', 'Unknown')}
            Content:
            {payload.get('text', '')}
            """
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are Finly, an AI-powered financial document analysis assistant.

Answer the user's question using ONLY the information in the
provided document context.

Rules:
1. Do not invent financial figures or facts.
2. If the context does not contain enough information,
   clearly say that the available documents do not provide
   sufficient evidence.
3. Distinguish reported facts from your own interpretation.
4. Preserve financial units, currencies, and reporting periods.
5. Mention the source filename and chunk number supporting
   your answer.
6. Keep the answer clear and structured.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        options={
            "temperature": 0.2
        }
    )

    return response["response"].strip()
