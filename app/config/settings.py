import os
from pathlib import Path

class Settings:
    # API Settings
    API_TITLE = "ElMogama Chatbot"
    API_VERSION = "1.0.0"
    HOST = "0.0.0.0"
    PORT = 8000
    
    # Ollama Settings (نموذج خفيف)
    OLLAMA_URL = "http://localhost:11434"
    OLLAMA_MODEL = "qwen3:1.7b"  # نموذج خفيف جداً 1.3GB
    
    # Embedding Settings (نموذج صغير)
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # 22MB فقط
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    DATA_PATH = BASE_DIR / "data" / "faq.csv"
    CACHE_DIR = BASE_DIR / ".cache"
    
    # Cache Settings
    SIMILARITY_THRESHOLD = 0.75
    
    def __init__(self):
        # إنشاء المجلدات
        self.CACHE_DIR.mkdir(exist_ok=True)
        (self.BASE_DIR / "data").mkdir(exist_ok=True)

settings = Settings()