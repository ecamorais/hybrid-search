import argparse

from ingest.pipeline import run


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", default="data/sample_corpus.jsonl")
    parser.add_argument("--index-dir", default="index_store")
    args = parser.parse_args()

    count = run(args.corpus, args.index_dir)
    print(f"Indexed {count} documents into {args.index_dir}")


if __name__ == "__main__":
    main()
