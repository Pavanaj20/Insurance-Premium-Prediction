from typing import Dict
from pydantic import BaseModel, Field

class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ...,
        description="The predicted category of the user",
    )

    confidence: float = Field(
        ...,
        description="Confidence of the prediction",
    )

    class_probabilities: Dict[str, float] = Field(
        ...,
        description="Probabilities for each class",
    )