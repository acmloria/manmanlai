import os, json, uuid
from typing import List, Dict
from datetime import datetime

CORRECTIONS_PATH = os.path.join("results", "corrections.jsonl")
REVIEWS_PATH = os.path.join("results", "teacher_reviews.jsonl")

def ensure_results_dir():
    os.makedirs("results", exist_ok=True)

def read_jsonl(path: str) -> List[dict]:
    if not os.path.exists(path):
        return []
    
    out = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    
    return out

def list_corrections() -> List[Dict]:
    ensure_results_dir()
    return read_jsonl(CORRECTIONS_PATH)

def append_review(
    source_record: Dict,
    teacher_text: str,
    teacher_name: str = "",
    notes: str = "",
    status: str = "approved"
) -> Dict:
    ensure_results_dir()

    review = {
        "review_id": str(uuid.uuid4()),
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": status,
        "teacher_name": teacher_name,
        "notes": notes,
        "source_id": source_record.get("id"), # Handle missing fields
        "source_timestamp": source_record.get("timestamp"),
        "source_model": source_record.get("model", ""),
        "input": source_record.get("input", ""),
        "ai_corrected": source_record.get("corrected", ""),
        "ai_feedback": source_record.get("feedback", []),
        "teacher_corrected": teacher_text
    }

    with open(REVIEWS_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(review, ensure_ascii=False) + "\n")

    return review
