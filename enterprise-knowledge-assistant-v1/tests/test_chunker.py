from langchain_core.documents import Document
from app.ingestion.chunker import split_documents

def test_split_documents_returns_chunks(): #no llm call in any of these
    docs=[Document(page_content=("This is a test sentence. "*100),metadata={"source":"test.pdf","page":1})]
    chunks=split_documents(docs)
    assert len(chunks) >1
    assert all(chunk.metadata["source"]=="test.pdf" for chunk in chunks)
    #all() is a Python built-in function used to check whether every element in an iterable satisfies a condition.
    #say chunks = [
    #{"metadata": {"source": "test.pdf"}},
    #   {"metadata": {"source": "other.pdf"}},
    # {"metadata": {"source": "test.pdf"}}
    # ]
    #True and False and True   -> all() returns False