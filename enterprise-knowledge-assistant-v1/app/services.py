import tempfile
from pathlib import Path
from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunker import split_documents
from app.retrieval.vectore_store import add_documents


def ingest_pdf_bytes(filename:str,content:bytes) ->dict:
    if not filename.lower().endswith(".pdf"):
        raise ValueError("Invalid file type. Only PDF files are supported.")
    if not content:
        raise ValueError("Empty file content. Please provide a valid PDF file.")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
        temp.write(content)
        temp_path = Path(temp.name)
    try:
        docs= load_pdf(temp_path)
        # Replace temporary filename with the user-visible filename in metadata.
        for doc in docs:
            doc.metadata["source"]=Path(filename).name
        chunks = split_documents(docs)
        count= add_documents(chunks)

        return {
            "filename": Path(filename).name,
            "pages_with_text": len(docs),
            "total_chunks": len(chunks),
            "chunks_indexed": count,
        }
    finally:
        Path(temp_path).unlink(missing_ok=True)  # Clean up the temporary file