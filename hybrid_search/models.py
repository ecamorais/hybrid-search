from typing import Any

from pydantic import BaseModel, Field


class Document(BaseModel):
    id: str
    text: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class IngestRequest(BaseModel):
    documents: list[Document]


class SearchHit(BaseModel):
    id: str
    text: str
    metadata: dict[str, Any]
    rrf_score: float
    dense_rank: int | None = None
    sparse_rank: int | None = None


class SearchResponse(BaseModel):
    query: str
    top_k: int
    results: list[SearchHit]
