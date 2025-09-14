import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config.settings import settings
from .core.chatbot_logic import chatbot
from .routes.chatbot import router

# إعداد الlogging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logging.info("🚀 Starting ElMogama Chatbot...")
    chatbot.initialize()
    yield
    # Shutdown
    logging.info("👋 Shutting down...")

# إنشاء التطبيق
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    lifespan=lifespan
)

# إضافة CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# إضافة المسارات
app.include_router(router, prefix="/api/v1")

# مسارات legacy للتوافق
app.include_router(router)

@app.get("/")
async def root():
    return {"message": "ElMogama Chatbot API", "docs": "/docs"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)