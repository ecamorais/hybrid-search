import argparse

from retrieval.hybrid_store import HybridStore


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--index-dir", default="index_store")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--topics", default=None, help="comma-separated topic filter")
    args = parser.parse_args()

    topics = args.topics.split(",") if args.topics else None

    store = HybridStore(args.index_dir)
    for doc_id, score in store.query_hybrid(args.query, top_k=args.top_k, topics=topics):
        print(f"{score:.4f}  {doc_id}")


if __name__ == "__main__":
    main()
