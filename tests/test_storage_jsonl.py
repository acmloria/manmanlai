import os, tempfile
from essay_corrector.storage.jsonl import JsonlStorage
from essay_corrector.models import CorrectionRecord, CorrectionResult

def test_jsonl_roundtrip():
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "x.jsonl")
        st = JsonlStorage(p, CorrectionRecord)
        rec = CorrectionRecord(input="hi", model="test", result=CorrectionResult(corrected="ok"))
        st.append(rec)
        all_ = st.read_all()
        assert len(all_) == 1
        assert all_[0].result.corrected == "ok"
