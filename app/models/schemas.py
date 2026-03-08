from pydantic import BaseModel


class FactCheckRequest(BaseModel):
    text: str


class FactCheckResponse(BaseModel):
    is_claim: bool
    credibility_score: float | None = None
    verdict: str | None = None
    reasoning: str | None = None