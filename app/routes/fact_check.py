from fastapi import APIRouter, HTTPException

from models.schemas import (
    FactCheckRequest,
    FactCheckResponse
)

from services.claim_detector import ClaimDetector
from services.fact_checker import FactChecker

router = APIRouter()

claim_detector = ClaimDetector()
fact_checker = FactChecker()


@router.post(
    "/fact-check",
    response_model=FactCheckResponse
)
async def fact_check(
    request: FactCheckRequest
):

    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty"
        )

    claim_result = claim_detector.detect(text)

    if not claim_result["is_claim"]:

        return FactCheckResponse(
            is_claim=False
        )

    verification = fact_checker.check(text)

    return FactCheckResponse(
        is_claim=True,
        credibility_score=verification[
            "credibility_score"
        ],
        verdict=verification["verdict"],
        reasoning=verification["reasoning"]
    )