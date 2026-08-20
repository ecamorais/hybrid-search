import pytest

from ingest.pipeline import run
from retrieval.fusion import reciprocal_rank_fusion
from retrieval.hybrid_store import HybridStore


def test_reciprocal_rank_fusion_combines_rankings():
    list_a = [("d1", 0.0), ("d2", 0.0), ("d3", 0.0)]
    list_b = [("d2", 0.0), ("d3", 0.0), ("d1", 0.0)]

    fused = reciprocal_rank_fusion([list_a, list_b], k=60)
    fused_ids = [doc_id for doc_id, _ in fused]

    assert fused_ids[0] in {"d1", "d2"}
    assert set(fused_ids) == {"d1", "d2", "d3"}


def test_reciprocal_rank_fusion_rewards_agreement():
    list_a = [("agree", 0.0), ("other_a", 0.0)]
    list_b = [("agree", 0.0), ("other_b", 0.0)]

    fused = reciprocal_rank_fusion([list_a, list_b], k=60)

    assert fused[0][0] == "agree"
    assert fused[0][1] > fused[1][1]


@pytest.fixture(scope="module")
def index_dir(tmp_path_factory):
    index_dir = tmp_path_factory.mktemp("index")
    run("data/sample_corpus.jsonl", index_dir)
    return index_dir


def test_query_hybrid_finds_doc_matching_both_signals(index_dir):
    store = HybridStore(index_dir)
    results = store.query_hybrid("combining keyword and vector search", top_k=5)
    ids = [doc_id for doc_id, _ in results]
    assert "doc18" in ids
