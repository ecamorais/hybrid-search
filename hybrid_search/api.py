import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from . import config
from .fusion import reciprocal_rank_fusion
from .indexer import HybridIndex
from .models import Document, IngestRequest, SearchHit, SearchResponse

logger = logging.getLogger("hybrid_search")

index = HybridIndex(model_name=config.DENSE_MODEL_NAME)


def _load_jsonl(path) -> list[Document]:
    docs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                docs.append(Document(**json.loads(line)))
    return docs


@asynccontextmanager
async def lifespan(app: FastAPI):
    if (config.INDEX_DIR / "index.pkl").exists():
        logger.info("loading index from %s", config.INDEX_DIR)
        index.load(config.INDEX_DIR)
    elif config.DEFAULT_CORPUS_PATH.exists():
        logger.info("building index from sample corpus %s", config.DEFAULT_CORPUS_PATH)
        index.build(_load_jsonl(config.DEFAULT_CORPUS_PATH))
        index.save(config.INDEX_DIR)
    yield


app = FastAPI(title="Hybrid Search API", lifespan=lifespan)


def _require_index() -> None:
    if not index.is_built:
        raise HTTPException(status_code=503, detail="index not built yet; POST /ingest first")


@app.get("/health")
def health():
    return {"status": "ok", "index_built": index.is_built, "documents": len(index.documents)}


@app.post("/ingest")
def ingest(req: IngestRequest):
    index.build(req.documents)
    index.save(config.INDEX_DIR)
    return {"status": "ok", "documents": len(index.documents)}


@app.get("/search", response_model=SearchResponse)
def search(q: str, top_k: int = config.DEFAULT_TOP_K, candidate_pool: int = config.CANDIDATE_POOL_SIZE):
    _require_index()

    dense_hits = index.dense_search(q, candidate_pool)
    sparse_hits = index.sparse_search(q, candidate_pool)

    dense_ids = [index.documents[i].id for i, _ in dense_hits]
    sparse_ids = [index.documents[i].id for i, _ in sparse_hits]

    dense_rank_by_id = {doc_id: rank for rank, doc_id in enumerate(dense_ids, start=1)}
    sparse_rank_by_id = {doc_id: rank for rank, doc_id in enumerate(sparse_ids, start=1)}

    fused = reciprocal_rank_fusion([dense_ids, sparse_ids], k=config.RRF_K)

    doc_by_id = {d.id: d for d in index.documents}
    results = [
        SearchHit(
            id=doc_by_id[doc_id].id,
            text=doc_by_id[doc_id].text,
            metadata=doc_by_id[doc_id].metadata,
            rrf_score=score,
            dense_rank=dense_rank_by_id.get(doc_id),
            sparse_rank=sparse_rank_by_id.get(doc_id),
        )
        for doc_id, score in fused[:top_k]
    ]

    return SearchResponse(query=q, top_k=top_k, results=results)


@app.get("/search/dense")
def search_dense(q: str, top_k: int = config.DEFAULT_TOP_K):
    _require_index()
    hits = index.dense_search(q, top_k)
    return [{"id": index.documents[i].id, "text": index.documents[i].text, "score": s} for i, s in hits]


@app.get("/search/sparse")
def search_sparse(q: str, top_k: int = config.DEFAULT_TOP_K):
    _require_index()
    hits = index.sparse_search(q, top_k)
    return [{"id": index.documents[i].id, "text": index.documents[i].text, "score": s} for i, s in hits]
