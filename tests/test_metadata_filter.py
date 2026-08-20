import pytest

from ingest.loader import load_corpus
from ingest.pipeline import run
from retrieval.dense_store import DenseStore
from retrieval.hybrid_store import HybridStore
from retrieval.sparse_store import SparseStore

BROAD_QUERY = "search retrieval and text ranking"


@pytest.fixture(scope="module")
def index_dir(tmp_path_factory):
    index_dir = tmp_path_factory.mktemp("index")
    run("data/sample_corpus.jsonl", index_dir)
    return index_dir


@pytest.fixture(scope="module")
def topic_by_doc_id():
    documents = load_corpus("data/sample_corpus.jsonl")
    return {doc.id: doc.metadata.get("topic") for doc in documents}


def test_dense_filters_to_single_topic(index_dir, topic_by_doc_id):
    results = DenseStore(index_dir).query_dense(BROAD_QUERY, top_k=10, topics=["programming"])
    assert results
    assert all(topic_by_doc_id[doc_id] == "programming" for doc_id, _ in results)


def test_sparse_filters_to_single_topic(index_dir, topic_by_doc_id):
    results = SparseStore(index_dir).query_sparse(BROAD_QUERY, top_k=10, topics=["programming"])
    assert results
    assert all(topic_by_doc_id[doc_id] == "programming" for doc_id, _ in results)


def test_hybrid_filters_to_single_topic(index_dir, topic_by_doc_id):
    results = HybridStore(index_dir).query_hybrid(BROAD_QUERY, top_k=10, topics=["programming"])
    assert results
    assert all(topic_by_doc_id[doc_id] == "programming" for doc_id, _ in results)


def test_hybrid_filters_to_multiple_topics(index_dir, topic_by_doc_id):
    topics = ["programming", "space"]
    results = HybridStore(index_dir).query_hybrid(BROAD_QUERY, top_k=10, topics=topics)
    assert results
    assert all(topic_by_doc_id[doc_id] in topics for doc_id, _ in results)
    seen_topics = {topic_by_doc_id[doc_id] for doc_id, _ in results}
    assert seen_topics == set(topics)
