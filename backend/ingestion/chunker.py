def chunk_text(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150
)-> list[str]:
  """
    Split text into overlapping character-based chunks.
  """

  if not text or not text.strip():
    return []

  if chunk_size <= 0:
    raise ValueError("chunk_size must be a positive integer.")
  if chunk_overlap < 0 or chunk_overlap >= chunk_size:
    raise ValueError("chunk_overlap must be a non-negative integer less than chunk_size.")

  text = " ".join(text.splitlines())

  chunks = []
  start = 0

  while start < len(text):
    end = min(start + chunk_size, len(text))

    if end < len(text):
      boundary = text.rfind(" ", start, end)
      if boundary > start:
        end = boundary

    chunk = text[start:end].strip()
    if chunk:
      chunks.append(chunk)

    if end == len(text):
      break

    start = end - chunk_overlap

  return chunks
