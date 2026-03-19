# Step 1: Setting Up Ollama

In this step you'll install Ollama and pull the models we need for the exercise.

## What is Ollama?

Ollama is a tool that lets you run large language models (LLMs) locally on your machine. Instead of sending your data to a cloud API, everything stays on your computer. Ollama also exposes a simple REST API on `http://localhost:11434` that we'll call from Python.

## 1.1 Install Ollama

### macOS

```bash
# Download from the website:
# https://ollama.com/download

# Or install via Homebrew:
brew install ollama
```

### Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows

Download the installer from [ollama.com/download](https://ollama.com/download). WSL2 is recommended for the best experience.

## 1.2 Start the Ollama Server

Ollama runs as a background service. Start it with:

```bash
ollama serve
```

> On macOS, if you installed via the app, it may already be running. You can check by visiting `http://localhost:11434` in your browser — you should see "Ollama is running".

## 1.3 Pull the Models

We need four models: one for embeddings and three for text generation. Pull them one at a time:

```bash
# Embedding model — used to convert text into vectors
ollama pull nomic-embed-text

# Small generation model (~1.3GB)
ollama pull llama3.2:1b

# Medium generation model (~2GB)
ollama pull llama3.2:3b

# Larger generation model (~4.1GB)
ollama pull mistral
```

This will take a few minutes depending on your internet connection.

## 1.4 Verify Everything Works

Run these commands to confirm your models are available:

```bash
# List installed models
ollama list
```

You should see all four models in the output.

Now test that generation works:

```bash
# Quick test — should print a short response
ollama run llama3.2:1b "Say hello in one sentence."
```

And test the API directly (this is how our Python code will talk to Ollama):

```bash
# Test the REST API
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:1b",
  "prompt": "Say hello in one sentence.",
  "stream": false
}'
```

You should get a JSON response with a `"response"` field containing the model's answer.

## 1.5 Understanding the Ollama API

Here are the two endpoints we'll use in this exercise:

| Endpoint | Purpose | Example |
|----------|---------|---------|
| `POST /api/embeddings` | Convert text to a vector | `{"model": "nomic-embed-text", "prompt": "some text"}` |
| `POST /api/generate` | Generate text from a prompt | `{"model": "llama3.2:1b", "prompt": "Hello", "stream": false}` |

> **Key concept**: We always set `"stream": false` so we get the complete response in one JSON object instead of a stream of tokens. This makes our Python code simpler.

## Done?

Once all four models are pulled and the API test works, move on to [../02-documents/README.md](../02-documents/README.md).
