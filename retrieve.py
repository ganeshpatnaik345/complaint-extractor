import re

from rank_bm25 import BM25Okapi

from chunking import load_chunks


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


class Retriever:
    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        corpus = [tokenize(chunk["heading"] + " " + chunk["text"])
                  for chunk in chunks]
        self.bm25 = BM25Okapi(corpus)

    def search(self, query: str, k: int = 3) -> list[dict]:
        scores = self.bm25.get_scores(tokenize(query))
        ranked = sorted(
            zip(scores, self.chunks),
            key=lambda item: item[0],
            reverse=True,
        )
        return [
            {"score": float(score), **chunk}
            for score, chunk in ranked[:k]
            if score > 0
        ]


if __name__ == "__main__":
    retriever = Retriever(load_chunks())
    for query in (
        "How long do I have to dispute a bill?",
        "What happens if I am charged twice?",
    ):
        print(f"\nQ: {query}")
        for hit in retriever.search(query):
            print(f"  {hit['score']:.2f}  {hit['id']}  {hit['text'][:60]}")
