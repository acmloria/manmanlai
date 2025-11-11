# src/essay_corrector/app_bootstrap.py
import os
from .openai_config import settings
from .services.llm import OpenAILLM
from .services.correction_service import CorrectionService
from .storage.jsonl import JsonlStorage
from .models import CorrectionRecord, TeacherReview

def build_service() -> CorrectionService:
    llm = OpenAILLM()
    corrections_store = JsonlStorage(
        os.path.join(settings.results_dir, settings.corrections_file),
        CorrectionRecord,
    )
    reviews_store = JsonlStorage(
        os.path.join(settings.results_dir, settings.reviews_file),
        TeacherReview,
    )
    return CorrectionService(llm, corrections_store, reviews_store)
