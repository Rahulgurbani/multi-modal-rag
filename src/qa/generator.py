from embeddings.embedder import VectorStore

class RAGQA:
    def __init__(self, index_path="data/index"):
        self.store = VectorStore()
        self.store.load(index_path)

    def retrieve_context(self, query, k=5):
        results = self.store.search(query, k)
        context = []
        citations = set()

        for r in results:
            context.append(r["content"])
            citations.add(r["page"])

        return "\n\n".join(context), sorted(list(citations))

    def answer(self, query):
        context, citations = self.retrieve_context(query)

        # Placeholder for LLM (we'll plug this in next)
        answer = (
            "Based on the retrieved document sections, the answer is:\n\n"
            + context[:800]
            + "\n\n(Source pages: "
            + ", ".join(map(str, citations))
            + ")"
        )

        return answer
