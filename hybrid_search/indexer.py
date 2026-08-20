import pickle
from pathlib import Path

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from .models import Document
from .text_utils import tokenize


class HybridIndex:
    """Holds a dense embedding matrix and a BM25 index over the same corpus."""

    def __init__(self, model_name: str):
        self.model_name = model_name
        self._model: SentenceTransformer | None = None
        self.documents: list[Document] = []
        self.doc_embeddings: np.ndarray | None = None
        self.bm25: BM25Okapi | None = None

    @property
    def model(self) -> SentenceTransformer:
        if self._model is None:
            self._model = SentenceTransformer(self.model_name)
        return self._model

    @property
    def is_built(self) -> bool:
        return self.bm25 is not None and self.doc_embeddings is not None

    def build(self, documents: list[Document]) -> None:
        if not documents:
            raise ValueError("cannot build an index from zero documents")
        self.documents = documents
        texts = [d.text for d in documents]
        self.doc_embeddings = self.model.encode(
            texts, normalize_embeddings=True, show_progress_bar=False, convert_to_numpy=True
        )
        self.bm25 = BM25Okapi([tokenize(t) for t in texts])

    def dense_search(self, query: str, top_k: int) -> list[tuple[int, float]]:
        q_emb = self.model.encode([query], normalize_embeddings=True, convert_to_numpy=True)[0]
        scores = self.doc_embeddings @ q_emb  # cosine similarity, both sides unit-normalized
        top = np.argsort(-scores)[:top_k]
        return [(int(i), float(scores[i])) for i in top]

    def sparse_search(self, query: str, top_k: int) -> list[tuple[int, float]]:
        scores = self.bm25.get_scores(tokenize(query))
        top = np.argsort(-scores)[:top_k]
        return [(int(i), float(scores[i])) for i in top]

    def save(self, directory: Path) -> None:
        directory.mkdir(parents=True, exist_ok=True)
        with open(directory / "index.pkl", "wb") as f:
            pickle.dump(
                {
                    "documents": self.documents,
                    "doc_embeddings": self.doc_embeddings,
                    "bm25": self.bm25,
                },
                f,
            )

    def load(self, directory: Path) -> None:
        with open(directory / "index.pkl", "rb") as f:
            state = pickle.load(f)
        self.documents = state["documents"]
        self.doc_embeddings = state["doc_embeddings"]
        self.bm25 = state["bm25"]
