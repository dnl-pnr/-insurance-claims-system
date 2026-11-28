
from pydantic import BaseModel, ConfigDict


class ClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    claim_id: int
    customer_name: str
    claim_type: str
    estimated_cost: float
    status: str
