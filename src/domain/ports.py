from abc import ABC, abstractmethod
from src.domain.entities import PredictionRequest, PredictionResult


class AbstractModelGateway(ABC):
    """
    Port for the ML Model.
    Adapters will implement this to wrap specific libraries (Torch, Sklearn, etc.)
    """

    @abstractmethod
    def predict(self, request: PredictionRequest) -> PredictionResult:
        raise NotImplementedError
