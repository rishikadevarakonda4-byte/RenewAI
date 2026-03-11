"""Vector store wrapper (stub). Integrates with ChromaDB or other vector DBs."""

class VectorStore:
    def __init__(self, persist_directory: str = None):
        self.persist_directory = persist_directory

    def add(self, id: str, embedding: list, metadata: dict = None):
        # stub: persist vector
        print(f"VectorStore.add {id}")

    def query(self, embedding: list, top_k: int = 5):
        # stub: return empty
        return []
