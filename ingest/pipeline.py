import pickle
from pathlib import Path

import chromadb

from ingest.embedder import Embedder
from ingest.loader import load_corpus
from ingest.sparse import build_bm25

CHROMA_COLLECTION = "corpus_dense"


def run(corpus_path: str | Path, index_dir: str | Path) -> int:
    index_dir = Path(index_dir)
    index_dir.mkdir(parents=True, exist_ok=True)

    documents = load_corpus(corpus_path)
    doc_ids = [doc.id for doc in documents]
    texts = [doc.text for doc in documents]
    metadatas = [doc.metadata for doc in documents]

    embedder = Embedder()
    embeddings = embedder.embed_documents(texts)

    client = chromadb.PersistentClient(path=str(index_dir / "chroma"))
    collection = client.get_or_create_collection(CHROMA_COLLECTION)
    collection.upsert(
        ids=doc_ids,
        embeddings=embeddings.tolist(),
        documents=texts,
        metadatas=metadatas,
    )

    bm25, tokenized_corpus = build_bm25(texts)
    with open(index_dir / "bm25.pkl", "wb") as f:
        pickle.dump(
            {
                "doc_ids": doc_ids,
                "tokenized_corpus": tokenized_corpus,
                "bm25": bm25,
                "metadatas": metadatas,
            },
            f,
        )

    return len(documents)
