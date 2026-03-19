# Step 3: Building the RAG Pipeline

In this step you'll complete two Python scripts that form the core RAG pipeline:

1. **`ingest.py`** — Reads documents, splits them into chunks, embeds them, and stores them in ChromaDB
2. **`query.py`** — Takes a question, retrieves relevant chunks, and generates an answer

## How RAG Works (The Big Picture)

```
                    INGESTION (one-time setup)
                    ========================
  Documents  →  Split into chunks  →  Embed each chunk  →  Store in ChromaDB

                    QUERY (every question)
                    =====================
  Question  →  Embed question  →  Find similar chunks  →  Build prompt  →  LLM  →  Answer
                                   (semantic search)      (context + question)
```

## 3.1 Complete `ingest.py`

Open `ingest.py` and fill in the four `# YOUR CODE HERE` sections:

1. **`load_documents()`** — Read `.txt` files from the documents directory
2. **`chunk_document()`** — Split each document into paragraphs
3. **`get_embedding()`** — Call Ollama's embedding API
4. **`store_in_chromadb()`** — Store embeddings in the vector database

Each section has detailed instructions in the comments above it.

### Run it

```bash
python 03-rag-pipeline/ingest.py
```

Expected output:
```
============================================================
Document Ingestion Pipeline
============================================================

1. Loading documents...
   Loaded 2 documents

2. Chunking documents...
   doc1_company_handbook.txt: 6 chunks
   doc2_product_faq.txt: 8 chunks
   Total chunks: 14

3. Embedding and storing in ChromaDB...
   Embedding chunk 1/14: doc1_company_handbook.txt_chunk_0
   Embedding chunk 2/14: doc1_company_handbook.txt_chunk_1
   ...

   Done! Stored 14 chunks in ChromaDB
   Database saved to: 03-rag-pipeline/chroma_data
```

## 3.2 Complete `query.py`

Open `query.py` and fill in the four `# YOUR CODE HERE` sections:

1. **`get_embedding()`** — Same as ingest.py (embed the question)
2. **`retrieve_context()`** — Search ChromaDB for similar chunks
3. **`build_prompt()`** — Combine context + question into a prompt
4. **`generate_answer()`** — Call Ollama's generation API

### Run it

```bash
python 03-rag-pipeline/query.py
```

### Test Questions to Try

These questions have clear answers in the documents so you can verify the RAG pipeline is working:

| Question | Expected Source | Key Detail to Look For |
|----------|----------------|----------------------|
| "How many days of PTO do employees get?" | Handbook | 20 days |
| "How much does the Standard plan cost?" | Product FAQ | $49/user/month |
| "What is the parental leave policy?" | Handbook | 12 weeks, fully paid |
| "What databases does AcmeAnalytics support?" | Product FAQ | PostgreSQL, MySQL, SQLite |
| "What is the hotel reimbursement limit?" | Handbook | $200/night |

> **Tip**: Try asking a question that ISN'T in the documents (e.g., "What color is the company logo?"). A good RAG system should say it doesn't have enough information rather than hallucinating an answer.

## Key Concepts to Understand

### Why do we chunk documents?
LLMs have limited context windows. By splitting documents into small chunks, we can retrieve only the most relevant pieces instead of stuffing in entire documents. This gives the model focused context and better answers.

### Why use the same embedding model for ingest AND query?
The embedding model creates a "meaning space" where similar texts are close together. If you embed documents with one model and questions with another, they'll be in different spaces and similarity search won't work.

### What is "semantic search"?
Traditional search matches keywords. Semantic search matches meaning. The question "How many vacation days do I get?" will find the chunk about "20 days of paid time off" even though it uses different words.

## Done?

Once your query script is working and you've tested a few questions, move on to [../04-benchmarking/README.md](../04-benchmarking/README.md).
