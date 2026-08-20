from ingest.loader import load_corpus
from retrieval.dense_store import DenseStore
from retrieval.hybrid_store import HybridStore
from retrieval.sparse_store import SparseStore

QUERIES: list[str] = [
    "memory safety without garbage collector",
    "sourdough starter",
    "combining keyword and vector search",
    "collapsed stellar core so dense a teaspoon weighs tons",
    "browning meat with high heat",
    "venomous predator",
    "readable dynamically typed language",
    "octopus solving puzzles",
    "wolf pack social behavior",
    "coral reef polyps building structure",
    "event horizon light cannot escape",
    "sleep and memory consolidation",
    "aerobic exercise strengthens the heart",
    "event-driven non-blocking server runtime",
    "content-addressable version control",
]

TOP_K = 3
CELL_WIDTH = 34
SNIPPET_LEN = 18
SEPARATOR = " | "


def format_cell(rank: int, doc_id: str, score: float, text: str) -> str:
    snippet = text[:SNIPPET_LEN] + ("..." if len(text) > SNIPPET_LEN else "")
    return f"{rank}. {doc_id} ({score:.2f}) {snippet}"


def format_row(cells: list[str]) -> str:
    return SEPARATOR.join(cell.ljust(CELL_WIDTH) for cell in cells)


def compare(index_dir: str = "index_store") -> None:
    id_to_text = {doc.id: doc.text for doc in load_corpus("data/sample_corpus.jsonl")}

    dense = DenseStore(index_dir)
    sparse = SparseStore(index_dir)
    hybrid = HybridStore(index_dir)

    headers = ["DENSE", "SPARSE", "HYBRID"]
    rule_width = len(format_row(headers))

    for query in QUERIES:
        print("=" * rule_width)
        print(f"Query: {query}")
        print("-" * rule_width)
        print(format_row(headers))

        dense_results = dense.query_dense(query, top_k=TOP_K)
        sparse_results = sparse.query_sparse(query, top_k=TOP_K)
        hybrid_results = hybrid.query_hybrid(query, top_k=TOP_K)

        for rank in range(TOP_K):
            row_cells = []
            for results in (dense_results, sparse_results, hybrid_results):
                if rank < len(results):
                    doc_id, score = results[rank]
                    cell = format_cell(rank + 1, doc_id, score, id_to_text[doc_id])
                else:
                    cell = ""
                row_cells.append(cell)
            print(format_row(row_cells))
        print()


if __name__ == "__main__":
    compare()
