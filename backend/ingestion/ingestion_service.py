from pathlib import Path
from uuid import uuid4

from ingestion.processors.pdf_processor import extract_text_from_pdf
from ingestion.chunker import chunk_text
from services.qdrant_service import store_document_chunk

def ingest_pdf(file_path: str):
  path = Path(file_path)

  extracted_text = extract_text_from_pdf(path)

  chunks = chunk_text(
    extracted_text
  )

  if(not chunks):
    raise ValueError(f"No chunks were created from the PDF file: {file_path}")

  document_id = str(uuid4())

  stored_points = []

  for index, chunk in enumerate(chunks):
    point_id = store_document_chunk(
      text = chunk,
      file_name = path.name,
      document_id = document_id,
      chunk_index = index
    )

    stored_points.append(point_id)

  return {
    "document_id": document_id,
    "file_name": path.name,
    "total_chunks": len(chunks),
    "stored_points": len(stored_points),
    "point_ids": stored_points
  }