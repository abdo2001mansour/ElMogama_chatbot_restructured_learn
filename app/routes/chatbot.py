import time
from fastapi import APIRouter, HTTPException
from ..dto.schemas import QuestionRequest, ChatResponse, HealthResponse
from ..core.chatbot_logic import chatbot

router = APIRouter()

@router.post("/ask", response_model=ChatResponse)
async def ask_question(request: QuestionRequest):
    """طرح سؤال على الchatbot"""
    start_time = time.time()
    
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="السؤال فارغ")
    
    answer = chatbot.search_answer(request.question.strip())
    elapsed_time = time.time() - start_time
    
    return ChatResponse(
        answer=answer,
        elapsed_time=round(elapsed_time, 2)
    )

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """فحص حالة النظام"""
    health = chatbot.health_check()
    return HealthResponse(**health)