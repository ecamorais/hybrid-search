import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INDEX_DIR = Path(os.environ.get("HYBRID_SEARCH_INDEX_DIR", BASE_DIR / "index_store"))
DEFAULT_CORPUS_PATH = Path(
    os.environ.get("HYBRID_SEARCH_CORPUS", BASE_DIR / "data" / "sample_corpus.jsonl")
)
DENSE_MODEL_NAME = os.environ.get(
    "HYBRID_SEARCH_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
)
RRF_K = int(os.environ.get("HYBRID_SEARCH_RRF_K", "60"))
DEFAULT_TOP_K = 10
CANDIDATE_POOL_SIZE = 100
