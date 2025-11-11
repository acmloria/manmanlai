from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
import uuid

class Change(BaseModel):
    from_: str = Field(serialization_alias = "from", validation_alias = "from", default = "")
    to: str = ""
    reason: str = ""

class CorrectionResult(BaseModel):
    corrected: str
    feedback: List[str] = []
    changes: List[Change] = []

class CorrectionRecord(BaseModel):
    id: str = Field(default_factory = lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory = lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    input: str
    model: str
    result: CorrectionResult

class TeacherReview(BaseModel):
    review_id: str = Field(default_factory = lambda: str(uuid.uuid4()))
    saved_at: str = Field(default_factory = lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    source_id: Optional[str] = None
    source_timestamp: Optional[str] = None
    source_model: Optional[str] = None
    status: str = "approved"
    teacher_name: str = ""
    notes: str = ""
    input: str = ""
    ai_corrected: str = ""
    ai_feedback: List[str] = []
    teacher_corrected: str = ""