import json
import sys

from chunking import load_chunks
from retrieve import Retriever


def run(path: str = "rag_questions.json"):
    with open(path, encoding="utf-8") as f:
        questions = json.load(f)

    retriever = Retriever(load_chunks())
    n_chunks = len(retriever.chunks)
    if n_chunks == 0:
        raise ValueError("No policy chunks were loaded")

    answerable = hit1 = hit3 = 0
    reciprocal_ranks = []
    top_scores = {"answerable": [], "unanswerable": []}

    for index, question in enumerate(questions, 1):
        hits = retriever.search(question["question"], k=n_chunks)
        ids = [hit["id"] for hit in hits]
        positions = {chunk_id: rank for rank, chunk_id in enumerate(ids, 1)}
        top_score = hits[0]["score"] if hits else 0.0
        shown = (
            ", ".join(f"{hit['id']} ({hit['score']:.1f})" for hit in hits[:3])
            or "(no match)"
        )

        if question["answerable"]:
            expected = question["expected"]
            if not expected:
                raise ValueError(
                    f"Question #{index} is answerable but has no expected chunks"
                )
            answerable += 1
            top_scores["answerable"].append(top_score)
            missing = [chunk_id for chunk_id in expected if chunk_id not in positions]
            rank = (
                max(positions[chunk_id] for chunk_id in expected)
                if not missing
                else None
            )
            hit1 += rank == 1
            hit3 += rank is not None and rank <= 3
            reciprocal_ranks.append(1 / rank if rank else 0.0)
            if rank is None:
                status = f"NOT FOUND (missing {missing})"
            else:
                status = f"all expected found by rank {rank}"
            print(
                f"#{index} {status} | expected {expected}\n"
                f"    top3: {shown}"
            )
        else:
            if question["expected"]:
                raise ValueError(
                    f"Question #{index} is unanswerable but has expected chunks"
                )
            top_scores["unanswerable"].append(top_score)
            print(
                f"#{index} UNANSWERABLE | top score {top_score:.1f}\n"
                f"    top3: {shown}"
            )

    if answerable == 0:
        raise ValueError("Question set has no answerable questions")
    print(f"\nAnswerable questions: {answerable}")
    print(
        f"hit@1 {hit1}/{answerable} | hit@3 {hit3}/{answerable} | "
        f"MRR {sum(reciprocal_ranks) / answerable:.2f}"
    )
    print("Top score, answerable:  ", [round(score, 1) for score in top_scores["answerable"]])
    print(
        "Top score, unanswerable:",
        [round(score, 1) for score in top_scores["unanswerable"]],
    )


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "rag_questions.json")
