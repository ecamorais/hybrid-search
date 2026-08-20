import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Document:
    id: str
    text: str
    metadata: dict


def load_corpus(path: str | Path) -> list[Document]:
    documents: list[Document] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            documents.append(
                Document(
                    id=record["id"],
                    text=record["text"],
                    metadata=record.get("metadata", {}),
                )
            )
    return documents
