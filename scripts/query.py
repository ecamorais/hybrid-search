import argparse

from retrieval.hybrid_store import HybridStore


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--index-dir", default="index_store")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    store = HybridStore(args.index_dir)
    for doc_id, score in store.query_hybrid(args.query, top_k=args.top_k):
        print(f"{score:.4f}  {doc_id}")


if __name__ == "__main__":
    main()
