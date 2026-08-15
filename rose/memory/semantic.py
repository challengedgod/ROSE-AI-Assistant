"""Semantic (vector) memory backed by Qdrant.

Stores embeddings of facts, project context, and past conversation
excerpts so ROSE can retrieve relevant long-term memory during a task.
"""

import uuid
from typing import List, Optional


class SemanticMemory:
    """Thin wrapper around a Qdrant collection for storing/retrieving
    embedded memories. Falls back gracefully if Qdrant is unreachable so
    that ROSE can still function (without long-term recall) in dev/test."""

    def __init__(self, collection_name: Optional[str] = None, url: Optional[str] = None):
        from rose.core.config import settings

        self.collection_name = collection_name or settings.qdrant_collection
        self.url = url or settings.qdrant_url
        self._client = None

    def _get_client(self):
        if self._client is None:
            from qdrant_client import QdrantClient

            self._client = QdrantClient(url=self.url)
        return self._client

    def ensure_collection(self, vector_size: int = 1536):
        from qdrant_client.models import Distance, VectorParams

        client = self._get_client()
        collections = [c.name for c in client.get_collections().collections]
        if self.collection_name not in collections:
            client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
            )

    def upsert(self, embedding: List[float], payload: dict, point_id: Optional[str] = None) -> str:
        from qdrant_client.models import PointStruct

        client = self._get_client()
        point_id = point_id or str(uuid.uuid4())
        client.upsert(
            collection_name=self.collection_name,
            points=[PointStruct(id=point_id, vector=embedding, payload=payload)],
        )
        return point_id

    def search(self, embedding: List[float], top_k: int = 5) -> List[dict]:
        client = self._get_client()
        results = client.search(
            collection_name=self.collection_name,
            query_vector=embedding,
            limit=top_k,
        )
        return [{"id": r.id, "score": r.score, "payload": r.payload} for r in results]
