from essay_corrector.models import CorrectionResult, Change

def test_change_alias():
    c = Change(**{"from": "A", "to": "B", "reason": "clarity"})
    assert c.from_ == "A"
    jd = c.model_dump(by_alias=True)
    assert jd["from"] == "A"

def test_result_model():
    res = CorrectionResult(corrected="OK", feedback=["a"], changes=[])
    assert res.corrected == "OK"
