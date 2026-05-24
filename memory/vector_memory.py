from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


class VectorMemory:

    def __init__(self):

        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.index = faiss.IndexFlatL2(384)

        self.texts = []

    def add(self, text):

        embedding = self.model.encode([text])
        self.index.add(np.array(embedding).astype("float32"))

        self.texts.append(text)

    def search(self, query):

        if len(self.texts) == 0:
            return "No memory available"

        embedding = self.model.encode([query])

        distances, indexes = self.index.search(
            np.array(embedding).astype("float32"),
            1
        )
        return self.texts[indexes[0][0]]