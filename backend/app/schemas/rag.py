from pydantic import BaseModel
from typing import List
from app.schemas.citations import Citation

class RagQueryRequest(BaseModel):
    question: str

class RagQueryResponse(BaseModel):
    answer: str
    citations: List[Citation]
