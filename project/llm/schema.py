from pydantic import BaseModel
from typing import List


class PredictionExplanation(BaseModel):

    predicted_action: str

    reasoning: str

    confidence: float

    supporting_sequences: List[str]
