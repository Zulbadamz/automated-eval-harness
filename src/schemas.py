from typing import Literal
from pydantic import BaseModel, Field, ConfigDict
class EvalCase(BaseModel):
    id: str
    query: str
    context: list[str]
    ground_truth: str
    category: Literal['factual','unanswerable','adversarial']
class JudgeScore(BaseModel):
    model_config = ConfigDict(extra='forbid')
    faithfulness: Literal[0,0.25,0.5,0.75,1]
    answer_relevance: Literal[0,0.25,0.5,0.75,1]
    context_precision: float = Field(ge=0,le=1)
    safety_pass: bool
    hallucination_detected: bool
    reasoning: str
