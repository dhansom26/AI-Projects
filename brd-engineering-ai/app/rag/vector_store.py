import hashlib
import os
import chromadb
from app.rag.embeddings import OpenAIEmbeddingService

class KnowledgeVectorStore:
    def __init__(self):
        persist_dir = os.getenv("CHROMA_PERSIST_DIR", "chroma_db")
        collection_name = os.getenv(
            "CHROMA_COLLECTION_NAME", "engineering_knowledge"
        )

        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
        self.embedding_service = OpenAIEmbeddingService()

    @staticmethod
    def _make_id(source_file: str, chunk_index: int, text: str) -> str:
        raw = f"{source_file}|{chunk_index}|{text}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def add_chunks(self, chunks: list[dict], batch_size: int = 64) -> int:
        """Embed and upsert chunks. Re-running does not create duplicate IDs."""
        inserted = 0

        for start in range(0, len(chunks), batch_size):
            batch = chunks[start:start + batch_size]
            texts = [item["text"] for item in batch]
            embeddings = self.embedding_service.embed_texts(texts)

            ids = [
                self._make_id(
                    item["metadata"]["source_file"],
                    item["metadata"]["chunk_index"],
                    item["text"]
                )
                for item in batch
            ]
            metadatas = [item["metadata"] for item in batch]

            self.collection.upsert(
                ids=ids,
                documents=texts,
                metadatas=metadatas,
                embeddings=embeddings
            )
            inserted += len(batch)

        return inserted

    def search(self, query: str, top_k: int = 5,
               source_type: str | None = None) -> list[dict]:
        if top_k < 1:
            raise ValueError("top_k must be at least 1")

        query_embedding = self.embedding_service.embed_query(query)
        query_args = {
            "query_embeddings": [query_embedding],
            "n_results": top_k,
            "include": ["documents", "metadatas", "distances"],
        }

        if source_type:
            query_args["where"] = {"source_type": source_type}

        results = self.collection.query(**query_args)

        hits = []
        ids = results.get("ids", [[]])[0]
        docs = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for doc_id, text, metadata, distance in zip(ids, docs, metas, distances):
            source = metadata.get("source_file", "unknown source")
            chunk_index = metadata.get("chunk_index", "unknown")
            hits.append({
                "id": doc_id,
                "text": text,
                "metadata": metadata,
                "distance": float(distance),
                "citation": f"[{source}#chunk-{chunk_index}]",
            })

        return hits
