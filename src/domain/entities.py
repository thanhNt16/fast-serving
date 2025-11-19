from dataclasses import dataclass
from typing import Optional


@dataclass
class PredictionResult:
    label: str
    score: float
    model_version: str


@dataclass
class PredictionRequest:
    text: str
    request_id: Optional[str] = None
