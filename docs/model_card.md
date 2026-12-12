# Model Card – AI-Powered IT Helpdesk Assistant

## 1. Model Information

- Model Name: all-MiniLM-L6-v2
- Model Type: Sentence Transformer
- Task: Text Embedding
- Framework: Sentence Transformers
- Application: Retrieval-Augmented Generation (RAG)

## 2. Model Purpose

The model converts text into numerical embeddings to identify semantically similar documents and user questions.

## 3. Intended Use

- IT support question retrieval.
- HR policy information retrieval.
- Work-from-home policy retrieval.
- Semantic search across internal knowledge documents.

## 4. Model Architecture

The model uses a MiniLM-based Transformer architecture to generate sentence embeddings.

FAISS performs semantic similarity search, while BM25 performs keyword-based retrieval.

## 5. Dataset

The project uses three sample text documents:

- IT Support Policy
- HR Leave Policy
- Work From Home Policy

## 6. Evaluation

- RAG evaluation questions: 5
- Passing evaluation cases: 5
- Evaluation pass rate: 100%

This result applies only to the predefined evaluation questions.

## 7. Limitations

- Retrieval quality depends on document quality.
- The model may not understand every domain-specific question.
- The model generates embeddings; it is not itself a conversational LLM.
- Evaluation is limited to a small sample dataset.
- Retrieved information should be verified for important decisions.

## 8. Ethical Considerations

- Only approved documents should be indexed.
- Sensitive employee information should not be uploaded.
- Human verification is recommended for important decisions.
- Answers should not replace official company policies.

## 9. Model Reference

Hugging Face: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
