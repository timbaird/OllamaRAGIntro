"""
query.py — RAG Query Script

This script takes a user question, finds relevant chunks from ChromaDB,
and sends them along with the question to an Ollama model for answering.

Run AFTER ingest.py:
    python 03-rag-pipeline/query.py

What you'll learn:
    - How semantic search works (query embedding vs stored embeddings)
    - How to construct a RAG prompt with retrieved context
    - How to call Ollama's generation API
"""

import os
import requests
import chromadb


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OLLAMA_BASE_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"
GENERATION_MODEL = "llama3.2:1b"  # We'll start with the smallest model

# Number of chunks to retrieve for each question
TOP_K = 3

# ChromaDB data directory (must match ingest.py)
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_data")


# ---------------------------------------------------------------------------
# Step 1: Connect to ChromaDB and retrieve relevant chunks
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should:
#   1. Connect to the existing ChromaDB collection
#   2. Embed the user's question using Ollama (same model as ingest!)
#   3. Query ChromaDB to find the TOP_K most similar chunks
#
# ChromaDB's collection.query() expects:
#   - query_embeddings: [embedding_vector]
#   - n_results: number of results to return
#
# It returns a dict with "documents", "metadatas", and "distances" lists.
#
# Hint: Reuse the get_embedding approach from ingest.py
# ---------------------------------------------------------------------------

def get_embedding(text):
    """Get an embedding vector for the given text from Ollama."""

    # YOUR CODE HERE — same as ingest.py
    # POST to /api/embeddings with model and prompt
    # Return the embedding vector
    pass


def retrieve_context(question):
    """Find the most relevant document chunks for the given question."""

    # Connect to ChromaDB
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    collection = client.get_collection(name="documents")

    # YOUR CODE HERE
    # 1. Get the embedding for the question
    # 2. Query the collection with query_embeddings and n_results=TOP_K
    # 3. Return the results dict
    pass


# ---------------------------------------------------------------------------
# Step 2: Build the prompt with retrieved context
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should construct a prompt string that:
#   1. Includes the retrieved document chunks as context
#   2. Includes the user's question
#   3. Instructs the model to answer based only on the provided context
#
# This is the key step in RAG — by putting relevant documents into the
# prompt, we ground the model's response in real information.
# ---------------------------------------------------------------------------

def build_prompt(question, retrieved):
    """Construct a RAG prompt with context and question."""

    # Extract the document texts from the retrieval results
    # retrieved["documents"] is a list of lists: [[doc1, doc2, doc3]]
    context_chunks = retrieved["documents"][0]
    sources = retrieved["metadatas"][0]

    # YOUR CODE HERE
    # Build a prompt string like:
    #
    # """Use the following context to answer the question. If the answer
    # is not in the context, say "I don't have enough information to answer."
    #
    # Context:
    # ---
    # [chunk 1 text]
    # (Source: filename)
    # ---
    # [chunk 2 text]
    # (Source: filename)
    # ---
    #
    # Question: [the user's question]
    #
    # Answer:"""
    #
    # Hint: Loop through context_chunks and sources together using zip()
    pass


# ---------------------------------------------------------------------------
# Step 3: Generate an answer using Ollama
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should call Ollama's /api/generate endpoint with the full prompt.
#
# The API expects:
#   {"model": "llama3.2:1b", "prompt": "your prompt", "stream": false}
#
# And returns (among other fields):
#   {"response": "the model's answer", "total_duration": 1234567890}
#
# Hint: total_duration is in nanoseconds — divide by 1e9 for seconds.
# ---------------------------------------------------------------------------

def generate_answer(prompt, model=GENERATION_MODEL):
    """Send the prompt to Ollama and return the response."""

    # YOUR CODE HERE
    # 1. POST to /api/generate with model, prompt, and stream=false
    # 2. Parse the JSON response
    # 3. Return a dict with:
    #    - "answer": the response text
    #    - "model": the model name
    #    - "duration_seconds": total_duration converted to seconds
    pass


# ---------------------------------------------------------------------------
# Main: Interactive query loop
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("RAG Query System")
    print(f"Using model: {GENERATION_MODEL}")
    print("Type 'quit' to exit")
    print("=" * 60)

    # Verify ChromaDB has data
    try:
        client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        collection = client.get_collection(name="documents")
        print(f"Connected to ChromaDB: {collection.count()} chunks available")
    except Exception as e:
        print(f"ERROR: Could not connect to ChromaDB: {e}")
        print("Did you run ingest.py first?")
        return

    while True:
        print("\n" + "-" * 40)
        question = input("Your question: ").strip()

        if question.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        if not question:
            continue

        # Step 1: Retrieve relevant context
        print("\nSearching for relevant context...")
        retrieved = retrieve_context(question)

        # Show what was retrieved (helpful for understanding RAG)
        print(f"\nRetrieved {len(retrieved['documents'][0])} chunks:")
        for i, (doc, meta) in enumerate(zip(retrieved["documents"][0], retrieved["metadatas"][0])):
            preview = doc[:80].replace("\n", " ")
            print(f"  {i+1}. [{meta['source']}] {preview}...")

        # Step 2: Build the prompt
        prompt = build_prompt(question, retrieved)

        # Step 3: Generate the answer
        print(f"\nGenerating answer with {GENERATION_MODEL}...")
        result = generate_answer(prompt)

        print(f"\nAnswer ({result['duration_seconds']:.1f}s):")
        print(result["answer"])


if __name__ == "__main__":
    main()
