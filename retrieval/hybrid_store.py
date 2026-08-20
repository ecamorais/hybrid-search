from pathlib import Path

from retrieval.dense_store import DenseStore
from retrieval.fusion import reciprocal_rank_fusion
from retrieval.sparse_store import SparseStore


class HybridStore:
    def __init__(self, index_dir: str | Path) -> None:
        self._dense = DenseStore(index_dir)
        self._sparse = SparseStore(index_dir)

    def query_hybrid(
        self, query: str, top_k: int = 5, candidate_k: int = 20
    ) -> list[tuple[str, float]]:
        dense_results = self._dense.query_dense(query, top_k=candidate_k)
        sparse_results = self._sparse.query_sparse(query, top_k=candidate_k)
        fused = reciprocal_rank_fusion([dense_results, sparse_results])
        return fused[:top_k]
