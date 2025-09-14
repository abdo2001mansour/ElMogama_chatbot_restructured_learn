# ElMogama Arabic FAQ Chatbot

This is an Arabic FAQ chatbot for ElMogama (King Abdulaziz Complex for Endowment Libraries) built with FastAPI, LangChain, and Ollama.

## Features

- **Arabic Language Support**: Specialized for Arabic FAQ responses
- **Semantic Search**: Uses embeddings for intelligent question matching
- **Response Caching**: Caches similar questions for faster responses
- **RESTful API**: FastAPI-based REST endpoints
- **Docker Support**: Fully containerized with Ollama integration
- **Health Monitoring**: Built-in health checks and monitoring
- **Scalable Architecture**: Modular design for easy maintenance

## Project Structure

```
ElMogama_chatbot_restructured/
├── app/
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py          # Configuration settings
│   ├── core/
│   │   ├── __init__.py
│   │   └── chatbot_logic.py     # Main chatbot logic
│   ├── dto/
│   │   ├── __init__.py
│   │   └── schemas.py           # Pydantic models
│   ├── routes/
│   │   ├── __init__.py
│   │   └── chatbot.py           # API endpoints
│   ├── __init__.py
│   └── main.py                  # FastAPI application
├── data/
│   └── faq.csv                  # FAQ dataset
├── .github/
│   └── workflows/
│       └── deploy.yml           # GitHub Actions workflow
├── Dockerfile                   # Docker configuration
├── requirements.txt            # Python dependencies
├── startup.sh                  # Container startup script
├── .dockerignore              # Docker ignore rules
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## API Endpoints

### Main Endpoints

- `POST /api/v1/ask` - Submit a question to the chatbot
- `GET /api/v1/health` - Health check endpoint
- `POST /api/v1/reload-cache` - Reload response cache
- `GET /api/v1/stats` - Get chatbot statistics

### Legacy Endpoints (for backward compatibility)

- `POST /ask` - Legacy ask endpoint
- `GET /health` - Legacy health endpoint
- `GET /reload_cache` - Legacy cache reload endpoint

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Git

### Running with Docker

1. Clone the repository:
```bash
git clone <repository-url>
cd ElMogama_chatbot_restructured
```

2. Build and run the container:
```bash
docker build -t ElMogama_chatbot_restructured .
docker run -p 8000:8000 -v $(pwd)/data:/app/data ElMogama_chatbot_restructured
```

3. Access the API:
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install and start Ollama:
```bash
# Install Ollama (Linux/macOS)
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service
ollama serve

# Pull the required model
ollama pull qwen3:1.7b
```

3. Run the application:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Configuration

The application can be configured via environment variables:

```bash
# Server settings
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Ollama settings
OLLAMA_BASE_URL=http://localhost:11434

# Cache settings
CACHE_SIMILARITY_THRESHOLD=0.45
CACHE_FLUSH_THRESHOLD=10
```

Create a `.env` file based on `.env.example` for local development.

## Deployment

### GitHub Actions

The project includes a GitHub Actions workflow for automated deployment:

1. Push code to the main/master branch
2. GitHub Actions builds and pushes Docker image to GitHub Container Registry
3. Deploys to your server via SSH

#### Required Secrets

Configure these secrets in your GitHub repository:

- `SERVER_HOST` - Your server's IP address
- `SERVER_USER` - SSH username
- `SERVER_SSH_KEY` - SSH private key
- `SERVER_PORT` - SSH port (usually 22)

### Manual Deployment

1. Build the Docker image:
```bash
docker build -t elmogama-chatbot .
```

2. Run on your server:
```bash
docker run -d \
  --name elmogama-chatbot \
  --restart unless-stopped \
  -p 8000:8000 \
  -v elmogama_data:/app/data \
  elmogama-chatbot
```

## API Usage Examples

### Ask a Question

```bash
curl -X POST "http://localhost:8000/api/v1/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "ما هي خدمات المجمع المتاحة؟"}'
```

Response:
```json
{
  "answer": "يقدم المجمع خدمات نشر الكتب، الرقمنة، وشراء المخطوطات",
  "cached": false,
  "elapsed_seconds": 1.25
}
```

### Health Check

```bash
curl "http://localhost:8000/health"
```

Response:
```json
{
  "status": "ok",
  "timestamp": "2025-09-07T21:51:00Z"
}
```

## Technical Details

- **Framework**: FastAPI for high-performance API
- **LLM**: Ollama with Qwen3:1.7b model for Arabic support
- **Embeddings**: Multilingual sentence transformers
- **Vector Store**: FAISS for efficient similarity search
- **Caching**: Semantic caching for improved performance
- **Container**: Docker with integrated Ollama

## Monitoring and Maintenance

- Health checks available at `/health`
- Logs are output to stdout/stderr
- Cache can be manually reloaded via `/reload-cache`
- Statistics available at `/api/v1/stats`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

## Support

For support and questions, please [create an issue](https://github.com/your-repo/issues) in the repository.
