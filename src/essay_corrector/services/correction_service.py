import json
from ..models import CorrectionRecord, CorrectionResult, TeacherReview
from ..prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
from ..storage.jsonl import JsonlStorage
from ..openai_config import settings
from ..logging_setup import get_logger

logger = get_logger(__name__)

class CorrectionService:
    def __init__(self, llm_client, corrections_store: JsonlStorage[CorrectionRecord], reviews_store: JsonlStorage[TeacherReview]):
        self.llm = llm_client
        self.corrections_store = corrections_store
        self.reviews_store = reviews_store

    def correct_essay(self, essay_text: str) -> CorrectionRecord:
        if not essay_text.strip():
            raise ValueError("Empty essay.")
        content = self.llm.correct(SYSTEM_PROMPT, USER_PROMPT_TEMPLATE.format(text=essay_text))

        # Parse JSON with a light fallback
        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            start, end = content.find("{"), content.rfind("}")
            if start != -1 and end != -1 and end > start:
                data = json.loads(content[start:end+1])
            else:
                logger.error("Model did not return JSON: %s", content)
                raise ValueError("Model did not return valid JSON.")

        result = CorrectionResult(**data)
        record = CorrectionRecord(input=essay_text, model=settings.model_name, result=result)
        self.corrections_store.append(record)
        return record

    def list_corrections(self):
        return self.corrections_store.read_all()

    def save_review(self, source: CorrectionRecord, teacher_text: str, status="approved", teacher_name="", notes=""):
        review = TeacherReview(
            source_id=source.id,
            source_timestamp=source.timestamp,
            source_model=source.model,
            status=status,
            teacher_name=teacher_name,
            notes=notes,
            input=source.input,
            ai_corrected=source.result.corrected,
            ai_feedback=source.result.feedback,
            teacher_corrected=teacher_text,
        )
        self.reviews_store.append(review)
        return review
