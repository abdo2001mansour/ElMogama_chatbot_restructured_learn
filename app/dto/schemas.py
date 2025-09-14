from pydantic import BaseModel
from typing import Optional

class QuestionRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    elapsed_time: Optional[float] = None

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    questions_count: int