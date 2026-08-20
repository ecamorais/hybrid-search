from pathlib import Path

import chromadb

from ingest.embedder import Embedder
from ingest.pipeline import CHROMA_COLLECTION


class DenseStore:
    def __init__(self, index_dir: str | Path) -> None:
        index_dir = Path(index_dir)
        client = chromadb.PersistentClient(path=str(index_dir / "chroma"))
        self._collection = client.get_collection(CHROMA_COLLECTION)
        self._embedder = Embedder()

    def query_dense(
        self, query: str, top_k: int = 5, topics: list[str] | None = None
    ) -> list[tuple[str, float]]:
        query_embedding = self._embedder.embed_query(query)
        where = {"topic": {"$in": topics}} if topics else None
        results = self._collection.query(
            query_embeddings=[query_embedding.tolist()], n_results=top_k, where=where
        )
        ids = results["ids"][0]
        distances = results["distances"][0]
        return list(zip(ids, distances))
