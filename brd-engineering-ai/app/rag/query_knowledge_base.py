import argparse
from dotenv import load_dotenv
from app.rag.vector_store import KnowledgeVectorStore

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Search the BRD Engineering RAG knowledge base"
    )
    parser.add_argument("query", help="Question to search for")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument(
        "--source-type",
        help="Optional folder filter, e.g. architecture_patterns"
    )
    args = parser.parse_args()

    store = KnowledgeVectorStore()
    hits = store.search(
        query=args.query,
        top_k=args.top_k,
        source_type=args.source_type
    )

    if not hits:
        print("No matching knowledge chunks found.")
        return

    for number, hit in enumerate(hits, start=1):
        print(f"\n--- Result {number} ---")
        print(f"Citation: {hit['citation']}")
        print(f"Source type: {hit['metadata'].get('source_type')}")
        print(f"Cosine distance: {hit['distance']:.4f}")
        print(hit["text"])

if __name__ == "__main__":
    main()
