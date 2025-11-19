from fastapi import APIRouter, Depends, HTTPException
from src.entrypoints.api.schemas import SentimentRequest, SentimentResponse
from src.entrypoints.dependencies import get_prediction_service
from src.services.use_cases import PredictionService
from src.domain.exceptions import DomainError

router = APIRouter()


@router.post("/predict", response_model=SentimentResponse)
def predict_sentiment(
    request: SentimentRequest,
    service: PredictionService = Depends(get_prediction_service),
):
    try:
        result = service.predict_sentiment(request.text)
        return SentimentResponse(
            label=result.label, score=result.score, model_version=result.model_version
        )
    except DomainError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal Server Error")
