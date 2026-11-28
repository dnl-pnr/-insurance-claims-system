from pydantic import BaseModel, Field


class ClaimCreate(BaseModel):
    customer_name: str = Field(min_length=1)
    claim_type: str = Field(min_length=1)
    estimated_cost: float = Field(ge=0)