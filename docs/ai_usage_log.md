# AI Usage Log – Day 19 Capstone

## 1. Project Information

Project: AI-Powered IT Helpdesk Assistant

## 2. AI Model Used

- Model: all-MiniLM-L6-v2
- Provider: Hugging Face Sentence Transformers
- Purpose: Generate text embeddings for semantic retrieval.

## 3. AI Components

| Component | Technology | Purpose |
|---|---|---|
| Text Embeddings | Sentence Transformers | Convert text into embeddings |
| Semantic Search | FAISS | Retrieve similar document chunks |
| Keyword Search | BM25 | Retrieve keyword-matching documents |
| API | FastAPI | Handle user questions |
| Security | Custom Guardrails | Detect suspicious prompts |

## 4. AI Development Assistance

AI assistance was used during development for:
- Understanding RAG architecture.
- Python code guidance.
- Debugging and troubleshooting.
- Test case preparation.
- Project documentation.

## 5. Human Verification

- Reviewed generated code and suggestions.
- Executed application tests.
- Verified RAG evaluation results.
- Tested security cases.
- Verified Docker deployment and GitHub Actions.

## 6. Responsible AI Practices

- Used sample policy documents.
- Avoided real employee personal data.
- Documented model limitations.
- Included security guardrails.
- Recommended human verification for important answers.

## 7. Limitations

The application uses embedding-based retrieval and does not call an external generative LLM API. AI development assistance does not replace human review.
