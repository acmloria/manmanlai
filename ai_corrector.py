import os
import uuid
import json
from typing import Dict, List
from datetime import datetime

from openai_config import get_openai_client
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

MODEL = "gpt-4o-mini"

class CorrectionError(Exception):
    """Custom exception for correction errors."""
    pass
    
def _ensure_results_dir() -> str:
    out_dir = "results"
    os.makedirs(out_dir, exist_ok=True)
    return out_dir
    
def _append_jsonl(path: str, record: dict) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def correct_essay(text: str) -> Dict[str, object]:
    if not text or not text.strip():
        raise CorrectionError("Input text is empty or invalid.")
    
    client = get_openai_client()
    user_prompt = USER_PROMPT_TEMPLATE.format(text=text)

    try:
        resp = client.chat.completions.create(
            model = "gpt-4o-mini",
            temperature = 0.2,
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ]
        )

        content = resp.choices[0].message.content

    except Exception as e:
        raise CorrectionError(f"OpenAI API call failed: {e}")
    

    # For parsing of JSON
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        start, end = content.find("{"), content.rfind("}")

        if start != -1 and end != -1 and end > start:
            data = json.loads(content[start:end + 1])
        else:
            raise ConnectionError(f"Model did not return valid JSON: {content}")
                                  
    corrected = data.get("corrected", "").strip()
    feedback = data.get("feedback", [])
    changes = data.get("changes", [])

    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rec_id = str(uuid.uuid4())

    record = {
        "id": rec_id,
        "timestamp": time_now,
        "input": text,
        "corrected": corrected,
        "feedback": feedback,
        "changes": changes,
        "model": MODEL
    }

    out_dir = _ensure_results_dir()
    jsonl_path = os.path.join(out_dir, "corrections.jsonl")
    _append_jsonl(jsonl_path, record)
    record['saved_to'] = jsonl_path

    return record