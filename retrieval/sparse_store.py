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

    def query_sparse(self, query: str, top_k: int = 5) -> list[tuple[str, float]]:
        scores = self._bm25.get_scores(tokenize(query))
        ranked = sorted(zip(self._doc_ids, scores), key=lambda pair: pair[1], reverse=True)
        return ranked[:top_k]
