from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class Claim(Base):
    __tablename__ = "claims"

    claim_id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    claim_type = Column(String, nullable=False)
    estimated_cost = Column(Float, nullable=False)
    status = Column(String, nullable=False, default="Submitted")