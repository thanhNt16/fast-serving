import pytest
from src.services.use_cases import PredictionService
from src.domain.entities import PredictionRequest, PredictionResult
from src.domain.ports import AbstractModelGateway


class MockModel(AbstractModelGateway):
    def predict(self, request: PredictionRequest) -> PredictionResult:
        return PredictionResult(label="MOCKED", score=0.99, model_version="v0")


def test_prediction_service():
    gateway = MockModel()
    service = PredictionService(gateway)

    result = service.predict_sentiment("test")

    assert result.label == "MOCKED"
    assert result.score == 0.99
