import pickle

import chromadb

from ingest.pipeline import CHROMA_COLLECTION, run


def test_run_indexes_all_documents(tmp_path):
    index_dir = tmp_path / "index"
    count = run("data/sample_corpus.jsonl", index_dir)

    assert count == 20

    client = chromadb.PersistentClient(path=str(index_dir / "chroma"))
    collection = client.get_collection(CHROMA_COLLECTION)
    assert collection.count() == 20

    with open(index_dir / "bm25.pkl", "rb") as f:
        state = pickle.load(f)
    assert len(state["doc_ids"]) == 20
