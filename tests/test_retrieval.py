import pytest

from ingest.pipeline import run
from retrieval.dense_store import DenseStore
from retrieval.sparse_store import SparseStore


@pytest.fixture(scope="module")
def index_dir(tmp_path_factory):
    index_dir = tmp_path_factory.mktemp("index")
    run("data/sample_corpus.jsonl", index_dir)
    return index_dir


def test_query_dense_finds_semantic_match(index_dir):
    store = DenseStore(index_dir)
    results = store.query_dense("venomous predator", top_k=5)
    ids = [doc_id for doc_id, _ in results]
    assert "doc3" in ids


def test_query_sparse_finds_keyword_match(index_dir):
    store = SparseStore(index_dir)
    results = store.query_sparse("memory safety", top_k=5)
    ids = [doc_id for doc_id, _ in results]
    assert "doc2" in ids
