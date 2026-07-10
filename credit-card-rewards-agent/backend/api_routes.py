from fastapi import APIRouter, HTTPException

from backend.models import (

    RecommendationRequest,
    RecommendationResponse
)

from agents.graph import graph


router = APIRouter()


@router.post(
    "/recommend",
    response_model=RecommendationResponse
)
def recommend_card(
    request: RecommendationRequest
):

    result = graph.invoke(

        {
            "query": request.query
        }
    )

    recommendation = result.get(
        "recommendation"
    )

    if not recommendation:

        raise HTTPException(

            status_code=404,

            detail="No recommendation found."
        )

    return recommendation