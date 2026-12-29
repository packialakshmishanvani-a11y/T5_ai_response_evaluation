# T5 — AI Response Evaluation

**MEGSYRA | Domain:** AI/ML & Generative AI | **Domain ID:** 26T-M2-AIML

## Aim
Create a repeatable evaluation script that measures required-term coverage on answerable cases and verifies abstention when supplied context does not contain the answer.

## Architecture
`Test set → model execution → answers → automated indicators → human review → prompt revision`

## Project Structure
```text
.
├── evaluate.py
├── test_cases.json
├── requirements.txt
├── .env.example
├── .gitignore
└── T5_ai_response_evaluation.pdf
```

## Setup & Run
```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
# Set OPENAI_API_KEY in your environment
python evaluate.py
```

## Expected Results
- `E01` covers required report sections (`methodology`, `testing`, `conclusion`).
- `E02` explicitly states that the context does not contain the reimbursement limit.
- Fabricated details fail the abstention check.
