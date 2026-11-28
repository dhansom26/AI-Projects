from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document

def load_pdf(file_path:str) -> list[Document]:
    """ Extract PDF text while retaining zero-based page metadata.""" # zero based for convenience in internal page index starting from 0
    reader=PdfReader(file_path)
    documents=[]
    for page_number,page in enumerate(reader.pages):
        text=(page.extract_text() or "").strip() #fallback mechanism for pages with no text
        documents.append(
            Document(
                page_content=text,
                metadata={"source":Path(file_path).name, 
                          "page": page_number+1,
                },
            )
        )#extra commas -Easier code maintenance,Cleaner Git diffs,Consistent
        #formatting,Important distinction: Trailing comma vs. tuple creation
    if not documents:
        raise ValueError("No extractable text found.The PDF may be scanned;OCR is not implemented")
        
    return documents
