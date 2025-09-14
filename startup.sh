#!/bin/bash

echo "🚀 Starting ElMogama Chatbot..."

# Install Ollama if not present
if ! command -v ollama &> /dev/null; then
    echo "📦 Installing Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
fi

# Start Ollama service
echo "🔄 Starting Ollama..."
ollama serve &
sleep 10

# Pull model
echo "⬇️ Downloading model..."
ollama pull qwen3:1.7b || ollama pull llama3.2:1b

# Start FastAPI
echo "🌐 Starting FastAPI..."
uvicorn app.main:app --host 0.0.0.0 --port 8000
