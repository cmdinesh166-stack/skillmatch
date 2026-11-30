import io

from docx import Document
from pypdf import PdfReader


def read_resume(filename: str, data: bytes) -> str:
    """Return the plain text of a PDF, DOCX or TXT resume."""
    name = filename.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(data))
        return " ".join((page.extract_text() or "") for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(io.BytesIO(data))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        return " ".join(parts)
    return data.decode("utf-8", errors="ignore")
