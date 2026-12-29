import json
import os
from openai import OpenAI

client = OpenAI()


def generate_answer(question, context):
    prompt = f"""
Use only this context to answer. If the answer is absent, state
that the context does not contain the information.

CONTEXT: {context}
QUESTION: {question}
"""
    r = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
    )
    return (r.choices[0].message.content or "").strip()


def evaluate_case(case):
    answer = generate_answer(case["question"], case["context"])
    lower = answer.lower()
    if case["required_terms"]:
        term_hits = sum(term.lower() in lower for term in case["required_terms"])
        coverage = term_hits / len(case["required_terms"])
        abstained = False
    else:
        coverage = None
        abstained = any(
            x in lower
            for x in [
                "does not contain",
                "not provided",
                "cannot determine",
                "not mentioned",
            ]
        )
    return {
        "id": case["id"],
        "answer": answer,
        "required_term_coverage": coverage,
        "abstention_check": abstained if not case["required_terms"] else None,
    }


def main():
    with open("test_cases.json", encoding="utf-8") as f:
        cases = json.load(f)
    results = [evaluate_case(c) for c in cases]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    print(
        "\nReview every answer manually; keyword checks are not proof of correctness."
    )


if __name__ == "__main__":
    main()
