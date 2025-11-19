from pydantic import BaseModel, Field


class SentimentRequest(BaseModel):
    text: str = Field(..., json_schema_extra={"example": "I love this product!"}, min_length=1)


class SentimentResponse(BaseModel):
    label: str
    score: float
    model_version: str
