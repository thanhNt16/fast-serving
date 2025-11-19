from src.domain.ports import AbstractModelGateway
from src.domain.entities import PredictionRequest, PredictionResult
from src.domain.exceptions import InvalidInputError


class PredictionService:
    def __init__(self, model_gateway: AbstractModelGateway):
        self.model_gateway = model_gateway

    def predict_sentiment(self, text: str, request_id: str = None) -> PredictionResult:
        if not text:
            raise InvalidInputError("Input text cannot be empty")

        # Create domain entity
        request = PredictionRequest(text=text, request_id=request_id)

        # Call the adapter
        result = self.model_gateway.predict(request)

        # Here we could add logging, DB saving, etc.

        return result
