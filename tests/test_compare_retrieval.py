import pytest

from ingest.pipeline import run
from retrieval.dense_store import DenseStore
from retrieval.hybrid_store import HybridStore
from retrieval.sparse_store import SparseStore
from scripts.compare_retrieval import QUERIES


def test_has_fifteen_queries():
    assert len(QUERIES) == 15


@pytest.fixture(scope="module")
def index_dir(tmp_path_factory):
    index_dir = tmp_path_factory.mktemp("index")
    run("data/sample_corpus.jsonl", index_dir)
    return index_dir


def test_all_stores_return_results_for_first_query(index_dir):
    query = QUERIES[0]
    assert len(DenseStore(index_dir).query_dense(query, top_k=3)) > 0
    assert len(SparseStore(index_dir).query_sparse(query, top_k=3)) > 0
    assert len(HybridStore(index_dir).query_hybrid(query, top_k=3)) > 0
