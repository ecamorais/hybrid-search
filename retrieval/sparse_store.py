import pickle
from pathlib import Path

from ingest.sparse import tokenize


class SparseStore:
    def __init__(self, index_dir: str | Path) -> None:
        index_dir = Path(index_dir)
        with open(index_dir / "bm25.pkl", "rb") as f:
            state = pickle.load(f)
        self._doc_ids: list[str] = state["doc_ids"]
        self._bm25 = state["bm25"]
        self._metadatas: list[dict] = state["metadatas"]

    def query_sparse(
        self, query: str, top_k: int = 5, topics: list[str] | None = None
    ) -> list[tuple[str, float]]:
        scores = self._bm25.get_scores(tokenize(query))
        candidates = zip(self._doc_ids, scores, self._metadatas)
        if topics is not None:
            candidates = (
                (doc_id, score, metadata)
                for doc_id, score, metadata in candidates
                if metadata.get("topic") in topics
            )
        ranked = sorted(candidates, key=lambda triple: triple[1], reverse=True)
        return [(doc_id, score) for doc_id, score, _ in ranked[:top_k]]
