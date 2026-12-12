# Prompt Card – AI-Powered IT Helpdesk Assistant

## 1. Purpose

This document describes the prompt handling and security approach used in the AI-powered IT Helpdesk Assistant.

## 2. Application Role

The assistant retrieves relevant information from approved IT support and company policy documents to answer employee questions.

## 3. Input

The application accepts employee questions through the `/ask` API endpoint.

Example:

"What is the work-from-home policy?"

## 4. Prompt Processing

1. Receive the user question.
2. Validate the input.
3. Check API authentication.
4. Apply security guardrails.
5. Retrieve relevant document chunks using BM25 and FAISS.
6. Prepare the response using retrieved information.
7. Return the answer with source references.

## 5. Security Measures

- API key authentication.
- Prompt injection pattern detection.
- Input validation.
- Rate limiting.
- Restricted access to protected API functionality.

## 6. Expected Output

The API returns:
- User question.
- Retrieved answer.
- Relevant source documents.

## 7. Limitations

- Pattern-based guardrails cannot detect every malicious prompt.
- Retrieval quality depends on available documents.
- Answers may be incomplete if relevant information is unavailable.
- Human verification is recommended for important decisions.

## 8. Responsible AI

- Use approved knowledge documents.
- Avoid sharing confidential information.
- Do not treat generated answers as a replacement for official policies.
- Verify important information before taking action.
