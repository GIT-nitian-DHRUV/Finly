import ollama

MODEL_NAME = "nomic-embed-text"

def generate_embedding(text: str) -> list[float]:
  """ Generate a vector embedding using the local Ollama model."""

  if not text or not text.strip():
    raise ValueError("Text cannot be empty")

  response = ollama.embed(
    model = MODEL_NAME,
    input = text
  )

  return response["embeddings"][0]