from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
import os

class VectorStore:
    def __init__(self, model_name="all-mpnet-base-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.metadata = []

    def build(self, chunks):
        texts = [c["content"] for c in chunks]
        embeddings = self.model.encode(texts, show_progress_bar=True)

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings).astype("float32"))

        self.metadata = chunks

    def save(self, path="data/index"):
        os.makedirs(path, exist_ok=True)
        faiss.write_index(self.index, f"{path}/index.faiss")
        with open(f"{path}/metadata.json", "w", encoding="utf-8") as f:
            json.dump(self.metadata, f, indent=2, ensure_ascii=False)

    def load(self, path="data/index"):
        self.index = faiss.read_index(f"{path}/index.faiss")
        with open(f"{path}/metadata.json", "r", encoding="utf-8") as f:
            self.metadata = json.load(f)

    def search(self, query, k=5):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(
            np.array(query_embedding).astype("float32"), k
        )

        return [self.metadata[i] for i in indices[0]]
