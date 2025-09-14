import time
import logging
from typing import Optional
import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
import json

from ..config.settings import settings

logger = logging.getLogger(__name__)

class SimpleChatbot:
    def __init__(self):
        self.model = None
        self.embeddings = None
        self.questions = []
        self.answers = []
        self.index = None
        self.loaded = False
    
    def initialize(self):
        """تحميل النموذج والبيانات"""
        try:
            logger.info("Loading embedding model...")
            self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
            
            logger.info("Loading CSV data...")
            df = pd.read_csv(settings.DATA_PATH)
            
            self.questions = df['question'].astype(str).tolist()
            self.answers = df['answer'].astype(str).tolist()
            
            logger.info(f"Processing {len(self.questions)} questions...")
            self.embeddings = self.model.encode(self.questions)
            
            # إنشاء FAISS index
            dimension = self.embeddings.shape[1]
            self.index = faiss.IndexFlatIP(dimension)  # Inner Product للسرعة
            
            # تطبيع الvectors للحصول على cosine similarity
            faiss.normalize_L2(self.embeddings)
            self.index.add(self.embeddings)
            
            self.loaded = True
            logger.info("✅ Chatbot ready!")
            
        except Exception as e:
            logger.error(f"❌ Initialization failed: {e}")
            raise
    
    def search_answer(self, question: str) -> str:
        """البحث عن إجابة للسؤال"""
        if not self.loaded:
            return "عذراً، الخدمة غير متاحة حالياً"
        
        try:
            # تحويل السؤال إلى embedding
            query_embedding = self.model.encode([question])
            faiss.normalize_L2(query_embedding)
            
            # البحث في الindex
            scores, indices = self.index.search(query_embedding, k=3)
            
            if scores[0][0] >= settings.SIMILARITY_THRESHOLD:
                return self.answers[indices[0][0]]
            else:
                # استخدام Ollama للأسئلة الجديدة
                return self._ask_ollama(question, self.answers[indices[0][0]])
                
        except Exception as e:
            logger.error(f"Search error: {e}")
            return "عذراً، حدث خطأ في البحث"
    
    def _ask_ollama(self, question: str, context: str) -> str:
        """استخدام Ollama للإجابة"""
        try:
            prompt = f"""أنت مساعد لمجمع الملك عبد العزيز للمكتبات الوقفية.

السياق: {context}
السؤال: {question}

أجب باللغة العربية بشكل مختصر ومفيد:"""

            response = requests.post(
                f"{settings.OLLAMA_URL}/api/generate",
                json={
                    "model": settings.OLLAMA_MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.1,
                        "num_predict": 150
                    }
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "عذراً، لم أتمكن من الإجابة")
            else:
                return context  # عودة للإجابة الأقرب
                
        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return context  # عودة للإجابة الأقرب
    
    def health_check(self) -> dict:
        """فحص حالة النظام"""
        return {
            "status": "ok" if self.loaded else "error",
            "model_loaded": self.loaded,
            "questions_count": len(self.questions) if self.loaded else 0
        }

# إنشاء instance عام
chatbot = SimpleChatbot()