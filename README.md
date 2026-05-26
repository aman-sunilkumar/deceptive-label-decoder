# Deceptive Label Decoder

A pure AI system built to expose corporate marketing deceptions on retail food products by translating complex, industrial ingredient lists into clear, objective health assessments.

## Architectural Strategy
- **Zero-Bloat Flow:** Bypassed heavy framework abstractions like LangChain or CrewAI. Built directly using raw HTTP calls and standard Python runtimes to keep the application lightweight, rapid, and easily debuggable.
- **Model-Level Determinism:** Leveraged OpenAI's Structured Outputs (`json_schema` with `strict: True`). By forcing native compliance with a Pydantic model at the inference layer, the system guarantees 100% reliable structural typing. 
- **Production Safety:** This design approach entirely mitigates conversational LLM drift and formatting inconsistencies, providing a type-safe data output structure ready for downstream applications.

## System Workflow

```text
[User Input: Product Name] 
       │
       ▼
[FastAPI Endpoints / CLI Input]
       │
       ▼
[Raw HTTP Call to OpenAI API] ───► Enforced by Pydantic Schema (strict=True)
       │
       ▼
[Structured JSON Output Response]
 ├── marketing_lie
 ├── hidden_ingredients_translation
 └── pragmatic_verdict

## Installation & Execution

1. Clone the repository.
2. Initialize and activate the virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
