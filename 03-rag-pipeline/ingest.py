"""
ingest.py — Document Ingestion Script

This script reads our source documents, splits them into chunks,
generates embeddings using Ollama, and stores everything in ChromaDB.

Run this script ONCE before using query.py:
    python 03-rag-pipeline/ingest.py

What you'll learn:
    - How to split documents into chunks
    - How to call Ollama's embedding API
    - How to store embeddings in a vector database (ChromaDB)
"""

import os
import requests
import chromadb


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OLLAMA_BASE_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"

# Path to our source documents (relative to the project root)
DOCUMENTS_DIR = os.path.join(os.path.dirname(__file__), "..", "02-documents")

# ChromaDB will store its data in this directory
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_data")


# ---------------------------------------------------------------------------
# Step 1: Read the documents
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should read all .txt files from the DOCUMENTS_DIR and return a list of
# dictionaries, each with "filename" and "content" keys.
#
# Hint: Use os.listdir() to find files, filter for .txt, and read each one.
# ---------------------------------------------------------------------------

def load_documents(directory):
    """Load all .txt files from the given directory."""
    documents = []

    # YOUR CODE HERE
    # Loop through files in the directory
    # For each .txt file, read its content and append to documents list
    # Each item should be: {"filename": "doc1.txt", "content": "full text..."}
    pass

    return documents


# ---------------------------------------------------------------------------
# Step 2: Split documents into chunks
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should split a document's content into chunks based on double newlines
# ("\n\n"). Each chunk should be stripped of leading/trailing whitespace,
# and empty chunks should be filtered out.
#
# Why chunk? LLMs have limited context windows, and smaller chunks mean
# more precise retrieval — we only pull in the relevant paragraphs,
# not the entire document.
# ---------------------------------------------------------------------------

def chunk_document(document):
    """Split a document into chunks (paragraphs)."""
    chunks = []

    # YOUR CODE HERE
    # Split document["content"] on double newlines
    # For each non-empty chunk, create a dict with:
    #   "text": the chunk text
    #   "source": the document's filename
    #   "chunk_id": a unique id (e.g., "filename_chunk_0", "filename_chunk_1")
    pass

    return chunks


# ---------------------------------------------------------------------------
# Step 3: Generate embeddings using Ollama
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should call Ollama's /api/embeddings endpoint to convert text into a
# vector (list of floats).
#
# The API expects a JSON body like:
#   {"model": "nomic-embed-text", "prompt": "your text here"}
#
# And returns:
#   {"embedding": [0.12, -0.45, 0.78, ...]}
#
# Hint: Use requests.post() and .json() to parse the response.
# ---------------------------------------------------------------------------

def get_embedding(text):
    """Get an embedding vector for the given text from Ollama."""

    # YOUR CODE HERE
    # 1. Make a POST request to f"{OLLAMA_BASE_URL}/api/embeddings"
    # 2. Send JSON with "model" and "prompt" keys
    # 3. Return the "embedding" field from the response
    pass


# ---------------------------------------------------------------------------
# Step 4: Store everything in ChromaDB
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should:
#   1. Create (or connect to) a ChromaDB collection called "documents"
#   2. For each chunk, generate an embedding and add it to the collection
#
# ChromaDB's collection.add() expects:
#   - ids: list of unique string IDs
#   - embeddings: list of embedding vectors
#   - documents: list of text strings
#   - metadatas: list of metadata dicts (we'll store the source filename)
#
# Hint: You can add items one at a time in a loop, or batch them all at once.
# ---------------------------------------------------------------------------

def store_in_chromadb(chunks):
    """Embed each chunk and store it in ChromaDB."""

    # Create a persistent ChromaDB client (saves to disk)
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

    # Delete the collection if it already exists (fresh start)
    try:
        client.delete_collection("documents")
    except ValueError:
        pass

    # Create the collection
    collection = client.create_collection(name="documents")

    # YOUR CODE HERE
    # Loop through each chunk:
    #   1. Call get_embedding(chunk["text"]) to get the vector
    #   2. Print progress (e.g., "Embedding chunk 1/15: chunk_id")
    #   3. Add to the collection using collection.add()
    #      - ids: [chunk["chunk_id"]]
    #      - embeddings: [embedding_vector]
    #      - documents: [chunk["text"]]
    #      - metadatas: [{"source": chunk["source"]}]
    pass

    return collection


# ---------------------------------------------------------------------------
# Main: Put it all together
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("Document Ingestion Pipeline")
    print("=" * 60)

    # Step 1: Load documents
    print("\n1. Loading documents...")
    documents = load_documents(DOCUMENTS_DIR)
    print(f"   Loaded {len(documents)} documents")

    if not documents:
        print("   ERROR: No documents found! Check DOCUMENTS_DIR path.")
        return

    # Step 2: Chunk documents
    print("\n2. Chunking documents...")
    all_chunks = []
    for doc in documents:
        doc_chunks = chunk_document(doc)
        all_chunks.extend(doc_chunks)
        print(f"   {doc['filename']}: {len(doc_chunks)} chunks")
    print(f"   Total chunks: {len(all_chunks)}")

    if not all_chunks:
        print("   ERROR: No chunks created! Check your chunk_document function.")
        return

    # Step 3 & 4: Embed and store
    print("\n3. Embedding and storing in ChromaDB...")
    collection = store_in_chromadb(all_chunks)
    print(f"\n   Done! Stored {collection.count()} chunks in ChromaDB")
    print(f"   Database saved to: {CHROMA_DB_DIR}")


if __name__ == "__main__":
    main()
