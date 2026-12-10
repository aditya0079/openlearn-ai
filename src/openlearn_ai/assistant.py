"""Simple local retrieval assistant with source-aware responses.

This module intentionally does not call a hosted language model. It ranks
local knowledge snippets using token overlap and returns excerpts with source
IDs. It is a transparent baseline that can be replaced by richer retrieval
or generation components later.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Passage:
    source: str
    text: str


@dataclass(frozen=True)
class SearchResult:
    passage: Passage
    score: float


def tokenize(text: str) -> set[str]:
    """Return normalized alphanumeric tokens, excluding tiny tokens."""
    return {token for token in re.findall(r"[a-z0-9]+", text.lower()) if len(token) > 1}


def load_markdown_folder(folder: str | Path) -> list[Passage]:
    """Load markdown files as passages; each file is one source."""
    root = Path(folder)
    passages: list[Passage] = []
    if not root.exists():
        return passages
    for path in sorted(root.glob("*.md")):
        content = path.read_text(encoding="utf-8").strip()
        if content:
            passages.append(Passage(source=path.name, text=content))
    return passages


def retrieve(query: str, passages: Iterable[Passage], limit: int = 3) -> list[SearchResult]:
    """Rank passages by a simple inverse-document-frequency weighted overlap."""
    query_terms = tokenize(query)
    corpus = list(passages)
    if not query_terms or not corpus or limit <= 0:
        return []

    document_terms = [tokenize(item.text) for item in corpus]
    scores: list[SearchResult] = []
    for passage, terms in zip(corpus, document_terms):
        overlap = query_terms & terms
        if not overlap:
            continue
        score = sum(
            1.0 + (len(corpus) / (1 + sum(term in doc for doc in document_terms)))
            for term in overlap
        )
        score /= max(1, len(query_terms)) ** 0.5
        scores.append(SearchResult(passage=passage, score=score))

    return sorted(scores, key=lambda item: item.score, reverse=True)[:limit]


def answer_from_sources(query: str, passages: Iterable[Passage], limit: int = 3) -> str:
    """Return retrieved excerpts and explicitly avoid inventing an answer."""
    results = retrieve(query, passages, limit=limit)
    if not results:
        return (
            "I could not find relevant material in the local knowledge base. "
            "Add a source document or rephrase the question."
        )

    lines = ["Relevant material found in the local knowledge base:"]
    for index, result in enumerate(results, start=1):
        excerpt = " ".join(result.passage.text.split())
        if len(excerpt) > 650:
            excerpt = excerpt[:647].rsplit(" ", 1)[0] + "..."
        lines.append(f"{index}. [{result.passage.source}] {excerpt}")
    lines.append(
        "Use these excerpts as evidence; verify the source and adapt the guidance "
        "to the learner's context. This prototype does not generate unsupported facts."
    )
    return "\n\n".join(lines)
