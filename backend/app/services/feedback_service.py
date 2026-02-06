import json
import os
from datetime import datetime
from app.core.config import settings

FEEDBACK_FILE = os.path.join(settings.BASE_DIR, "storage", "feedback.jsonl")

def save_feedback(feedback: dict) -> None:
    os.makedirs(os.path.dirname(FEEDBACK_FILE), exist_ok=True)

    record = {
        **feedback,
        "timestamp": datetime.utcnow().isoformat(),
    }

    with open(FEEDBACK_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
