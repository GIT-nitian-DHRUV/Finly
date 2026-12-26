from pathlib import Path
from pypdf import PdfReader

def extract_text_from_pdf(file_path:Path) -> str:
  """Extracts text from a PDF file.
     Returns the extracted text as a string.
  """

  path = Path(file_path)

  if not path.exists():
    raise FileNotFoundError(f"File not found: {file_path}")

  if path.suffix.lower() != ".pdf":
    raise ValueError(f"Invalid file type: {file_path}. Only PDF files are supported.")

  reader = PdfReader(str(path))

  extract_pages = []
  for page_number,page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    if text and text.strip():  # Check if text is not None and not empty
      extract_pages.append(text.strip())
  if not extract_pages:
    raise ValueError(f"No text found in the PDF file: {file_path}")

  return "\n\n".join(extract_pages)
   
