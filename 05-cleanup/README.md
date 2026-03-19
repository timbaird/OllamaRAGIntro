# Step 5: Cleanup

When you're done with the exercise, follow these steps to remove Ollama, downloaded models, and any artifacts from your machine.

## 5.1 Remove Downloaded Models

Each model takes up several GB. Remove them individually or all at once:

```bash
# Remove models one by one
ollama rm nomic-embed-text
ollama rm llama3.2:1b
ollama rm llama3.2:3b
ollama rm mistral

# Verify they're gone
ollama list
```

## 5.2 Uninstall Ollama

### macOS (App install)

1. Quit Ollama from the menu bar (click the Ollama icon → Quit)
2. Drag Ollama from `/Applications` to the Trash
3. Remove Ollama data:

```bash
rm -rf ~/.ollama
```

### macOS (Homebrew)

```bash
brew uninstall ollama
rm -rf ~/.ollama
```

### Linux

```bash
# Stop the service
sudo systemctl stop ollama
sudo systemctl disable ollama

# Remove the binary
sudo rm /usr/local/bin/ollama

# Remove the service file
sudo rm /etc/systemd/system/ollama.service
sudo systemctl daemon-reload

# Remove models and data
rm -rf ~/.ollama

# (Optional) Remove the ollama user
sudo userdel ollama
sudo groupdel ollama
```

### Windows

1. Open **Settings → Apps → Installed Apps**
2. Find Ollama and click **Uninstall**
3. Delete the models folder: `%USERPROFILE%\.ollama`

## 5.3 Remove Project Artifacts

Remove the ChromaDB data and Python virtual environment:

```bash
# From the project root directory

# Remove the vector database
rm -rf 03-rag-pipeline/chroma_data

# Remove the virtual environment
rm -rf venv

# (Optional) Remove the entire project
cd ..
rm -rf OllamaRAGIntro
```

## 5.4 Disk Space Summary

Here's approximately how much space each component uses:

| Component | Approximate Size |
|-----------|-----------------|
| Ollama application | ~100MB |
| `nomic-embed-text` model | ~274MB |
| `llama3.2:1b` model | ~1.3GB |
| `llama3.2:3b` model | ~2GB |
| `mistral` model | ~4.1GB |
| ChromaDB data | ~1MB |
| Python venv | ~200MB |
| **Total** | **~8GB** |

After cleanup, all of this space will be reclaimed.
