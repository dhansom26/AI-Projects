from dotenv import load_dotenv
from app.rag.document_loader import load_documents
from app.rag.chunking import create_chunks
from app.rag.vector_store import KnowledgeVectorStore

def main():
    load_dotenv()

    documents = load_documents("knowledge_base")
    chunks = create_chunks(documents, max_chars=1200)

    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created:   {len(chunks)}")

    store = KnowledgeVectorStore()
    count = store.add_chunks(chunks)

    print(f"Chunks upserted:  {count}")
    print("RAG knowledge base is ready.")

if __name__ == "__main__":
    main()
