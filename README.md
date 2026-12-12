# AI-Powered IT Helpdesk Assistant

## Project Details
- Track: AI/ML GenAI
- Project: AI-Powered IT Helpdesk Assistant with RAG, Evaluation and Observability
- GitHub: https://github.com/BhargaviAbbireddy/Day-19-AIML-GenAI-Capstone

## Problem
Employees spend time searching IT support and policy documents. This project helps retrieve relevant information quickly.

## Solution
1. User submits a question.
2. API validates the API key.
3. Security guardrails check the prompt.
4. BM25 and FAISS retrieve relevant document chunks.
5. API returns an answer with source citations.

## Features
- Hybrid RAG retrieval
- Source citations
- API key authentication
- Prompt injection guardrails
- Rate limiting
- Circuit breaker
- Monitoring metrics
- Automated tests
- Docker deployment
- GitHub Actions CI

## Technologies
Python, FastAPI, Sentence Transformers, FAISS, BM25, SlowAPI, Docker and GitHub Actions.

## Sample Data
- IT Support Policy
- HR Leave Policy
- Work From Home Policy

## Testing Results
- Automated tests: 8/8 passed
- RAG evaluation: 5/5 passed
- Security tests: 4/4 passed
- GitHub Actions CI: Passed

These results apply only to the predefined test cases.

## Monitoring
The /metrics endpoint reports request count, average latency, estimated external AI API cost and request history. Metrics are stored in memory and reset on restart. No external LLM API is used.

## API Endpoints
- GET /health
- GET /docs
- GET /metrics
- POST /ask

## Run Locally
1. pip install -r requirements.txt
2. $env:API_KEY="your-demo-key"
3. uvicorn main:app --host 127.0.0.1 --port 8000
4. Open http://127.0.0.1:8000/docs

## Run with Docker
1. docker build -t day19-ai-helpdesk .
2. docker run -d --name day19-ai-helpdesk-container -p 8080:8000 -e API_KEY=your-demo-key day19-ai-helpdesk
3. Open http://127.0.0.1:8080/docs

## Limitations
- Five predefined RAG evaluation questions.
- Four predefined security cases.
- Regex guardrails cannot prevent every prompt injection.
- Human verification is required for important decisions.
