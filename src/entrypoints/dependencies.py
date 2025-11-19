from functools import lru_cache
from fastapi import Depends
from src.adapters.ml_model import FakeSentimentModel
from src.services.use_cases import PredictionService
from src.domain.ports import AbstractModelGateway


@lru_cache()
def get_model_gateway() -> AbstractModelGateway:
    # In a real app, you might load heavy models here or use a lifespan event
    return FakeSentimentModel()


def get_prediction_service(
    gateway: AbstractModelGateway = Depends(get_model_gateway),
) -> PredictionService:
    return PredictionService(gateway)
