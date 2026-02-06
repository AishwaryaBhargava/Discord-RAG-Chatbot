from pydantic import BaseModel
from typing import Optional

class FeedbackRequest(BaseModel):
    question: str
    answer: str
    rating: int  # 1–5
    comment: Optional[str] = None
