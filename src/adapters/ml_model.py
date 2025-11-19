from src.domain.ports import AbstractModelGateway
from src.domain.entities import PredictionRequest, PredictionResult


class FakeSentimentModel(AbstractModelGateway):
    """
    A simple rule-based model adapter to simulate ML inference.
    In production, this would load a pickle/onnx file.
    """

    def __init__(self):
        self.version = "v1.0.0-rule-based"
        print(f"Loading model {self.version}...")

    def predict(self, request: PredictionRequest) -> PredictionResult:
        text = request.text.lower()
        if "bad" in text or "terrible" in text or "sad" in text:
            label = "NEGATIVE"
            score = 0.95
        elif "good" in text or "great" in text or "happy" in text:
            label = "POSITIVE"
            score = 0.98
        else:
            label = "NEUTRAL"
            score = 0.55

        return PredictionResult(label=label, score=score, model_version=self.version)
