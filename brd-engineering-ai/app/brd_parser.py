
from pathlib import Path
import fitz  # PyMuPDF


def extract_text_from_brd(file_path: str) -> str:
    """
    Extract text from a PDF or TXT BRD document.
    """

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(
            f"BRD file not found: {file_path}"
        )

    # Check file type
    extension = path.suffix.lower()

    if extension == ".txt":
        text = path.read_text(encoding="utf-8")

    elif extension == ".pdf":
        text_parts = []

        with fitz.open(path) as pdf_document:

            if pdf_document.page_count == 0:
                raise ValueError("The PDF contains no pages.")

            for page_number, page in enumerate(pdf_document):
                page_text = page.get_text("text")
                text_parts.append(page_text)

        text = "\n".join(text_parts)

    else:
        raise ValueError(
            "Unsupported file type. Please provide a PDF or TXT file."
        )

    # Basic validation
    text = text.strip()

    if not text:
        raise ValueError(
            "No readable text found. The PDF may be scanned or image-only."
        )

    return text
