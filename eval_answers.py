import json
import sys

from chunking import load_chunks
from rag_answer import REFUSAL, answer_question
from retrieve import Retriever


def run(path: str = "rag_questions.json"):
    with open(path, encoding="utf-8") as f:
        questions = json.load(f)
    retriever = Retriever(load_chunks())
    good = 0

    for index, question in enumerate(questions, 1):
        try:
            result = answer_question(question["question"], retriever)
        except Exception as error:
            print(f"#{index} FAILED: {error}")
            continue

        problems = []
        if question["answerable"]:
            if not result["answerable"]:
                problems.append("refused an answerable question")
            else:
                text = result["answer"].lower()
                missing = [
                    fact for fact in question.get("facts", [])
                    if fact.lower() not in text
                ]
                if missing:
                    problems.append(f"missing facts {missing}")
                expected = set(question["expected"])
                if not expected <= set(result["citations"]):
                    problems.append(
                        f"citations {result['citations']} lack {sorted(expected)}"
                    )
                if (
                    question.get("requires_not_covered")
                    and not result["not_covered"]
                ):
                    problems.append("did not list the unsupported question part")
        else:
            if result["answerable"]:
                problems.append("answered an unanswerable question")
            if result["answer"] != REFUSAL:
                problems.append("did not use the exact refusal")
            if result["citations"]:
                problems.append("a refusal included citations")
            if not result["not_covered"]:
                problems.append("a refusal did not list the uncovered request")

        good += int(not problems)
        status = "OK" if not problems else "PROBLEM: " + "; ".join(problems)
        print(f"#{index} {status}")
        print(
            f"    answer: {result['answer']}\n"
            f"    cited: {result['citations']}\n"
            f"    not covered: {result['not_covered']}"
        )

    print(f"\nAll checks passed: {good}/{len(questions)}")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "rag_questions.json")
