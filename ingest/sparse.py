import re

from rank_bm25 import BM25Okapi

_TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return _TOKEN_RE.findall(text.lower())


def build_bm25(texts: list[str]) -> tuple[BM25Okapi, list[list[str]]]:
    tokenized_corpus = [tokenize(text) for text in texts]
    return BM25Okapi(tokenized_corpus), tokenized_corpus
