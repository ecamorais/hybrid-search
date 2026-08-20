import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from hybrid_search import config
from hybrid_search.indexer import HybridIndex
from hybrid_search.models import Document


def load_documents(path: Path) -> list[Document]:
    docs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                docs.append(Document(**json.loads(line)))
    return docs


def main():
    parser = argparse.ArgumentParser(description="Build the hybrid search index from a JSONL corpus")
    parser.add_argument("corpus", nargs="?", default=str(config.DEFAULT_CORPUS_PATH))
    parser.add_argument("--index-dir", default=str(config.INDEX_DIR))
    args = parser.parse_args()

    documents = load_documents(Path(args.corpus))
    index = HybridIndex(model_name=config.DENSE_MODEL_NAME)
    print(f"embedding {len(documents)} documents with {config.DENSE_MODEL_NAME}...")
    index.build(documents)
    index.save(Path(args.index_dir))
    print(f"index saved to {args.index_dir}")


if __name__ == "__main__":
    main()
