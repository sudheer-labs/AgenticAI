from pydantic import BaseModel


class RecommendationRequest(BaseModel):

    query: str


class CardRecommendation(BaseModel):

    card_name: str

    reward_value: float

    effective_return: float

    reward_type: str

    reward_unit: str


class RecommendationResponse(BaseModel):

    message: str

    best_card: CardRecommendation

    alternatives: list[CardRecommendation]