# Ollama RAG Intro

A hands-on exercise that walks you through setting up a local LLM with Ollama, building a simple RAG (Retrieval-Augmented Generation) pipeline, and comparing how different models perform on the same task.

## What You'll Learn

1. **Local LLM Setup** — Install and run Ollama with multiple models
2. **RAG Fundamentals** — Embed documents, store them in a vector database, and retrieve relevant context for prompts
3. **Model Comparison** — Run the same prompt across different models and compare speed and quality

## Prerequisites

- Python 3.10+
- macOS, Linux, or Windows (WSL2 recommended)
- At least 8GB of RAM (16GB recommended)
- ~10GB free disk space for models

## Project Structure

```
OllamaRAGIntro/
├── 01-setup/           # Step 1: Install Ollama and pull models
├── 02-documents/       # Step 2: Source documents for our RAG pipeline
├── 03-rag-pipeline/    # Step 3: Build the ingest and query scripts
├── 04-benchmarking/    # Step 4: Compare models on the same prompt
├── 05-cleanup/         # Step 5: Remove Ollama and artifacts from your machine
└── requirements.txt    # Python dependencies
```

## Getting Started

### 1. Clone this repo

```bash
git clone <repo-url>
cd OllamaRAGIntro
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Follow the exercises in order

Start with [01-setup/README.md](01-setup/README.md) and work through each numbered directory.

## Tech Stack

| Component | Tool | Why |
|-----------|------|-----|
| LLM Runtime | [Ollama](https://ollama.com) | Simple local model management |
| Vector Store | [ChromaDB](https://www.trychroma.com) | Runs in-process, no server needed |
| Embeddings | Ollama (`nomic-embed-text`) | Keeps everything local and consistent |
| HTTP Calls | Python `requests` | No framework magic — you see every API call |

## Models We'll Use

| Model | Size | Purpose |
|-------|------|---------|
| `nomic-embed-text` | ~274MB | Generating embeddings for documents and queries |
| `llama3.2:1b` | ~1.3GB | Small/fast model for comparison |
| `llama3.2:3b` | ~2GB | Medium model for comparison |
| `mistral` | ~4.1GB | Larger model for comparison |
