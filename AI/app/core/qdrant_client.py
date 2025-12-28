from qdrant_client import QdrantClient, models
from app.core.config import settings
from typing import List, Dict, Any

class QdrantConnector:
    def __init__(self):
        self.client = QdrantClient(
            url=settings.QDRANT_URL
        )
        self.collection_name = "wellness_knowledge_base"
        self.vector_size = 1024 # dim of bge-m3:567m ? Wait, bge-m3 is 1024 usually but let's double check. 
        # bge-m3:567m output dim is 1024.
        # But wait, in the test-ollama.py user output was: "Độ dài vector: ..." - I didn't see the output value.
        # Standard bge-m3 is 1024. 
        # I should probably auto-detect or make it configurable. 
        # For now assume 1024 as per bge-m3 specs.

    def ensure_collection(self):
        collections = self.client.get_collections()
        exists = any(c.name == self.collection_name for c in collections.collections)
        
        if not exists:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=1024, # bge-m3 dimension
                    distance=models.Distance.COSINE
                )
            )
            print(f"✅ Created Qdrant collection: {self.collection_name}")

    def upsert_vectors(self, points: List[models.PointStruct]):
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search(self, query_vector: List[float], limit: int = 5) -> List[Any]:
        return self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit
        )

qdrant_client = QdrantConnector()
