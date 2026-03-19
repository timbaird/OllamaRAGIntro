# Step 2: Understanding the Source Documents

In this step you'll review the documents that our RAG pipeline will use as its knowledge base.

## What is RAG?

**Retrieval-Augmented Generation (RAG)** is a pattern where you:

1. **Store** documents by converting them into numerical vectors (embeddings) and saving them in a vector database
2. **Retrieve** the most relevant chunks when a user asks a question
3. **Generate** an answer by giving the LLM both the question AND the retrieved context

This means the model answers based on your actual documents instead of relying only on its training data. It reduces hallucination and lets you use private/current information that the model has never seen.

## Our Documents

We have two fictional documents about "Acme Corp":

| File | Content | Why it's useful |
|------|---------|----------------|
| `doc1_company_handbook.txt` | Employee policies (remote work, leave, equipment, expenses, reviews) | Factual, structured data with specific numbers |
| `doc2_product_faq.txt` | Product FAQ for "AcmeAnalytics" platform (pricing, features, security, API) | Q&A format with concrete details |

### Take a minute to read both files

Open each file and skim through them. Notice that the content has:
- **Specific numbers** (e.g., "20 days PTO", "$49 per user per month") — easy to verify in answers
- **Distinct topics** — so we can test whether retrieval finds the right chunks
- **Plain language** — no complex formatting to worry about

## How We'll Process These Documents

In the next step, we'll:

1. **Split** each document into smaller chunks (paragraphs)
2. **Embed** each chunk using Ollama's `nomic-embed-text` model — this converts text into a vector (a list of numbers) that captures its meaning
3. **Store** the vectors in ChromaDB so we can search them later

```
Document Text  →  Embedding Model  →  Vector [0.12, -0.45, 0.78, ...]  →  ChromaDB
```

When a user asks a question, we embed the question the same way, then find the stored chunks whose vectors are most similar. This is called **semantic search** — it finds content by meaning, not just keyword matching.

## Done?

Once you've read through both documents, move on to [../03-rag-pipeline/README.md](../03-rag-pipeline/README.md).
