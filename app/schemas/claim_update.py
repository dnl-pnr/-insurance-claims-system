
from pydantic import BaseModel, Field


class ClaimUpdate(BaseModel):
    customer_name: str | None = Field(default=None, min_length=1)
    claim_type: str | None = Field(default=None, min_length=1)
    estimated_cost: float | None = Field(default=None, ge=0)
    status: str | None = None