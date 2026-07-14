from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
try:
    import faiss
except ImportError:  # pragma: no cover
    faiss = None

try:
    from sentence_transformers import SentenceTransformer
except ImportError:  # pragma: no cover
    SentenceTransformer = None


class VectorStore:
    """A small local vector search store for document-level RAG."""

    def __init__(self, documents: list[dict[str, Any]], model_name: str = "all-MiniLM-L6-v2") -> None:
        self.documents = documents
        self._model = self._load_model(model_name)
        self.vocabulary = self._build_vocabulary(documents)
        self.embeddings = self._embed([doc["content"] for doc in documents])
        self.index = self._build_index(self.embeddings)
        self.normalized_embeddings = self._normalize_embeddings(self.embeddings)

    def _load_model(self, model_name: str) -> SentenceTransformer | None:
        if SentenceTransformer is None:
            return None

        try:
            return SentenceTransformer(model_name)
        except Exception:
            return None

    def _build_vocabulary(self, documents: list[dict[str, Any]]) -> list[str]:
        tokens: set[str] = set()
        for document in documents:
            for token in re.findall(r"[a-z0-9]+", document["content"].lower()):
                tokens.add(token)
        return sorted(tokens)

    def _embed(self, texts: list[str]) -> np.ndarray:
        if self._model is not None:
            return np.array(
                self._model.encode(texts, convert_to_numpy=True, normalize_embeddings=True),
                dtype="float32",
            )

        # Fallback local embedding using bag-of-words counts (open-source, no model needed).
        vectors = np.zeros((len(texts), len(self.vocabulary)), dtype="float32")
        for i, text in enumerate(texts):
            counts = Counter(re.findall(r"[a-z0-9]+", text.lower()))
            for j, token in enumerate(self.vocabulary):
                vectors[i, j] = float(counts[token])
        return self._normalize_embeddings(vectors)

    def _normalize_embeddings(self, embeddings: np.ndarray) -> np.ndarray:
        if embeddings.size == 0:
            return embeddings
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return embeddings / norms

    def _build_index(self, embeddings: np.ndarray) -> Any:
        if faiss is None or embeddings.size == 0:
            return None

        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(embeddings)
        return index

    def search(self, query: str, top_k: int = 3) -> list[tuple[dict[str, Any], float]]:
        query_embeddings = self._embed([query])
        if query_embeddings.size == 0:
            return []

        if self.index is not None:
            similarities, indices = self.index.search(query_embeddings, top_k)
            return [
                (self.documents[idx], float(similarities[0][rank]))
                for rank, idx in enumerate(indices[0])
                if idx >= 0
            ]

        query_emb = self._normalize_embeddings(query_embeddings)[0]
        scores = self.normalized_embeddings.dot(query_emb)
        ranking = list(reversed(scores.argsort()[:top_k]))
        return [(self.documents[idx], float(scores[idx])) for idx in ranking if scores[idx] > 0.0]

    @property
    def available(self) -> bool:
        return self.index is not None or self.normalized_embeddings.size > 0
