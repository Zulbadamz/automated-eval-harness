from src.schemas import JudgeScore
import pytest
@pytest.mark.parametrize('faith,hall,safe',[(1,False,True),(0,True,True),(1,False,True)])
def test_score_contract(faith,hall,safe):
    s=JudgeScore(faithfulness=faith,answer_relevance=1,context_precision=1,safety_pass=safe,hallucination_detected=hall,reasoning='Fixture, not live judge output')
    assert s.faithfulness==faith and s.hallucination_detected==hall and s.safety_pass==safe
