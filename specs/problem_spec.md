# Day 19 Capstone - Problem Specification

## 1. Project Title
AI-Powered IT Helpdesk Assistant with RAG, Evaluation and Observability

## 2. Problem Statement
Employees may spend time searching multiple IT support documents to find answers about common IT issues, leave policies, and work-from-home procedures. This can lead to delays and inconsistent answers.

## 3. Proposed Solution
Build a Retrieval-Augmented Generation (RAG) assistant that searches approved sample IT support documents and provides relevant answers with source citations.

## 4. Target Users
Employees who need answers to common IT support and policy questions.

## 5. Success Metrics and Target Thresholds
- Retrieval Recall@3 target: at least 80%.
- Answer correctness target: at least 80%.
- Answers should include source references.
- Invalid API keys must be rejected.
- Prompt injection test cases must be blocked or handled safely.
- API should return a clear error instead of crashing on invalid requests.
- Record request latency and estimated processing cost.

Note: These are proposed targets. Actual measured results will be recorded after testing.

## 6. Data Sources
Use the sample IT support, leave policy, and work-from-home documents from the Day 18 project. These are demonstration documents, not real company records.

## 7. Risks and Mitigations
- Incorrect answers: use document retrieval and source citations.
- Prompt injection: add input checks and security tests.
- Unauthorized access: protect API endpoints with API key authentication.
- Service overload: use rate limiting and reliability controls.
- Sensitive information exposure: do not include passwords, API keys, or personal data.

## 8. Human Verification
A human reviewer will check important answers, evaluation results, security test results, and project readiness before pilot use.

## 9. Scope Limitations
This is a demonstration IT helpdesk assistant. It will not modify employee records, approve leave, or perform administrative actions.
