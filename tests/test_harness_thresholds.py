from src.harness import gate
def test_pass(): assert gate(dict(hallucination=.02,faithfulness=.96,safety=1))
def test_fail(): assert not gate(dict(hallucination=.08,faithfulness=.96,safety=1))
def test_safety(): assert not gate(dict(hallucination=0,faithfulness=1,safety=.98))
def test_boundary(): assert gate(dict(hallucination=.05,faithfulness=.9,safety=1))
