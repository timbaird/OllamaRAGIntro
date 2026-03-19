"""
benchmark.py — Model Comparison Script

This script runs the same set of questions through the RAG pipeline using
different Ollama models, then compares the results side-by-side.

Run AFTER ingest.py (documents must be in ChromaDB):
    python 04-benchmarking/benchmark.py

What you'll learn:
    - How different models compare on the same task
    - The trade-offs between model size, speed, and quality
    - How to structure a simple evaluation
"""

import os
import time
import requests
import chromadb


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OLLAMA_BASE_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"

# The models we'll compare
MODELS = [
    "llama3.2:1b",
    "llama3.2:3b",
    "mistral",
]

# Number of chunks to retrieve
TOP_K = 3

# ChromaDB data directory (must match ingest.py)
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "..", "03-rag-pipeline", "chroma_data")

# Test questions — these have verifiable answers in our documents
TEST_QUESTIONS = [
    "How many days of paid time off do employees receive per year?",
    "How much does the AcmeAnalytics Standard plan cost?",
    "What is the parental leave policy at Acme Corp?",
]


# ---------------------------------------------------------------------------
# RAG functions (reused from query.py)
# ---------------------------------------------------------------------------
# TODO: Complete these functions.
# These are the same functions from query.py — you can copy your working
# implementations here, or refactor them into a shared module if you prefer.
# ---------------------------------------------------------------------------

def get_embedding(text):
    """Get an embedding vector for the given text from Ollama."""

    # YOUR CODE HERE — same as query.py
    pass


def retrieve_context(question):
    """Find the most relevant document chunks for the given question."""
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    collection = client.get_collection(name="documents")

    # YOUR CODE HERE — same as query.py
    pass


def build_prompt(question, retrieved):
    """Construct a RAG prompt with context and question."""

    # YOUR CODE HERE — same as query.py
    pass


# ---------------------------------------------------------------------------
# Step 1: Generate an answer with a specific model and measure performance
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should:
#   1. Call Ollama's /api/generate with the given model and prompt
#   2. Measure the total time taken
#   3. Return a dict with the results
#
# Hint: Use time.time() before and after the API call to measure wall-clock
# time. Also check the response for "total_duration" (nanoseconds) and
# "eval_count" (number of tokens generated).
# ---------------------------------------------------------------------------

def generate_with_model(prompt, model):
    """Generate a response using the specified model and return metrics."""

    start_time = time.time()

    # YOUR CODE HERE
    # 1. POST to /api/generate with model, prompt, and stream=false
    # 2. Calculate wall-clock time using time.time() - start_time
    # 3. Extract from response JSON:
    #    - "response": the generated text
    #    - "total_duration": total time in nanoseconds
    #    - "eval_count": number of tokens generated (if available)
    # 4. Return a dict with:
    #    - "model": model name
    #    - "answer": response text
    #    - "wall_time_seconds": wall-clock time
    #    - "total_duration_seconds": total_duration / 1e9
    #    - "tokens_generated": eval_count (or 0 if not available)
    #    - "response_length": length of the response text
    pass


# ---------------------------------------------------------------------------
# Step 2: Run the benchmark
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should:
#   1. For each test question, retrieve context ONCE (it's the same for all models)
#   2. Build the prompt ONCE
#   3. Run the prompt through EACH model
#   4. Collect all results
#
# Think about why we retrieve context and build the prompt only once:
# we want to compare the MODELS, not the retrieval. Same input → different outputs.
# ---------------------------------------------------------------------------

def run_benchmark():
    """Run all test questions through all models and collect results."""
    all_results = []

    for i, question in enumerate(TEST_QUESTIONS):
        print(f"\n{'='*60}")
        print(f"Question {i+1}/{len(TEST_QUESTIONS)}: {question}")
        print(f"{'='*60}")

        # YOUR CODE HERE
        # 1. Call retrieve_context(question)
        # 2. Call build_prompt(question, retrieved)
        # 3. For each model in MODELS:
        #    a. Print which model is generating
        #    b. Call generate_with_model(prompt, model)
        #    c. Append the result (add "question" key to the result dict)
        #    d. Print a short preview of the answer
        pass

    return all_results


# ---------------------------------------------------------------------------
# Step 3: Display the comparison
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should print a formatted comparison of the results, grouped by question.
#
# For each question, show a table-like comparison with:
#   - Model name
#   - Response time (seconds)
#   - Response length (characters)
#   - Number of tokens generated
#   - First 100 characters of the answer (as a preview)
#
# Hint: Use f-strings with alignment (e.g., f"{'text':<20}") for neat columns.
# ---------------------------------------------------------------------------

def display_results(results):
    """Print a formatted comparison of benchmark results."""

    # Group results by question
    questions = list(dict.fromkeys(r["question"] for r in results))

    for question in questions:
        question_results = [r for r in results if r["question"] == question]

        print(f"\n{'='*70}")
        print(f"Q: {question}")
        print(f"{'='*70}")

        # YOUR CODE HERE
        # Print a header row: Model | Time | Length | Tokens | Preview
        # Then for each result in question_results, print a data row
        # Example format:
        #   Model              Time(s)   Length  Tokens  Preview
        #   llama3.2:1b        1.2       245     62      Employees receive 20 days...
        #   llama3.2:3b        2.8       312     78      At Acme Corp, employees...
        #   mistral            4.1       287     71      According to the handbook...
        pass

    # Print a summary
    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")

    # YOUR CODE HERE (optional but encouraged)
    # Calculate and display average time and length per model across all questions
    # This helps students see the overall speed/quality trade-off
    pass


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("RAG Model Benchmark")
    print(f"Models: {', '.join(MODELS)}")
    print(f"Questions: {len(TEST_QUESTIONS)}")
    print("=" * 60)

    # Verify ChromaDB is populated
    try:
        client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        collection = client.get_collection(name="documents")
        count = collection.count()
        if count == 0:
            print("ERROR: ChromaDB collection is empty. Run ingest.py first!")
            return
        print(f"ChromaDB: {count} chunks available")
    except Exception as e:
        print(f"ERROR: Could not connect to ChromaDB: {e}")
        print("Did you run ingest.py first?")
        return

    # Verify all models are available
    print("\nChecking models...")
    for model in MODELS:
        try:
            resp = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
            available = [m["name"] for m in resp.json().get("models", [])]
            if not any(model in m for m in available):
                print(f"  WARNING: {model} not found. Run: ollama pull {model}")
        except requests.ConnectionError:
            print("ERROR: Cannot connect to Ollama. Is it running? (ollama serve)")
            return

    # Run the benchmark
    results = run_benchmark()

    if results:
        display_results(results)
    else:
        print("\nNo results generated. Check your implementations above.")


if __name__ == "__main__":
    main()
