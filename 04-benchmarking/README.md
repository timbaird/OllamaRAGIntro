# Step 4: Benchmarking Models

In this step you'll run the same RAG queries across three different models and compare their performance.

## Why Benchmark?

Not all models are equal. Larger models tend to give better answers but take longer. Depending on your use case, a smaller, faster model might be "good enough." Benchmarking helps you make that trade-off decision with real data.

## Our Models

| Model | Parameters | Size on Disk | Expected Behavior |
|-------|-----------|--------------|-------------------|
| `llama3.2:1b` | 1 billion | ~1.3GB | Fastest, but may miss nuance or give shorter answers |
| `llama3.2:3b` | 3 billion | ~2GB | Good balance of speed and quality |
| `mistral` | 7 billion | ~4.1GB | Slowest, but typically most detailed and accurate |

## 4.1 Complete `benchmark.py`

Open `benchmark.py` and fill in the `# YOUR CODE HERE` sections:

1. **RAG functions** — Copy your working implementations from `query.py` (or import them)
2. **`generate_with_model()`** — Call Ollama with a specific model and collect metrics
3. **`run_benchmark()`** — Run each question through each model
4. **`display_results()`** — Format and print the comparison

### Run it

```bash
python 04-benchmarking/benchmark.py
```

This will take a few minutes as each question runs through all three models.

## 4.2 What to Look For

When reviewing the results, consider:

- **Speed vs. Quality** — Is the fastest model's answer actually wrong, or just shorter?
- **Consistency** — Do all models get the factual details right (PTO days, pricing, etc.)?
- **Hallucination** — Does any model add information that isn't in the documents?
- **Verbosity** — Longer answers aren't always better. Which model is most concise while still being accurate?

## 4.3 Experiment (Optional)

Try modifying the benchmark to explore further:

- **Change `TOP_K`** — What happens with 1 chunk vs. 5 chunks of context?
- **Add your own questions** — Try questions that span both documents
- **Try a question with no answer** — How does each model handle "I don't know"?
- **Add a new model** — Pull another model (`ollama pull phi3`) and add it to the `MODELS` list

## What You've Learned

By completing this exercise, you've built:

1. A document ingestion pipeline (chunking + embedding + vector storage)
2. A semantic search system (query embedding + similarity matching)
3. A RAG query system (retrieval + prompt construction + generation)
4. A model comparison framework (same input, different models, measured output)

These are the same fundamental building blocks used in production RAG systems — just at a much larger scale.

## Cleanup

When you're done with the exercise, see [../05-cleanup/README.md](../05-cleanup/README.md) for instructions on removing Ollama, models, and other artifacts from your machine.
