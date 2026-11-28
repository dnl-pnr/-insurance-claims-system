
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import engine, SessionLocal, Base
from app.models.claim import Claim
from app.schemas.claim_create import ClaimCreate
from app.schemas.claim_update import ClaimUpdate
from app.schemas.claim_response import ClaimResponse


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Insurance Claims System")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Insurance Claims System API is running"}


@app.get("/claims", response_model=list[ClaimResponse])
def get_claims(db: Session = Depends(get_db)):
    return db.query(Claim).all()


@app.get("/claims/{claim_id}", response_model=ClaimResponse)
def get_claim(claim_id: int, db: Session = Depends(get_db)):
    claim = db.get(Claim, claim_id)

    if claim is None:
        raise HTTPException(status_code=404, detail="Claim not found")

    return claim


@app.post("/claims", response_model=ClaimResponse, status_code=201)
def create_claim(claim_data: ClaimCreate, db: Session = Depends(get_db)):
    new_claim = Claim(
        customer_name=claim_data.customer_name,
        claim_type=claim_data.claim_type,
        estimated_cost=claim_data.estimated_cost,
        status="Submitted"
    )

    db.add(new_claim)
    db.commit()
    db.refresh(new_claim)

    return new_claim


@app.patch("/claims/{claim_id}", response_model=ClaimResponse)
def update_claim(claim_id: int, claim_data: ClaimUpdate, db: Session = Depends(get_db)):
    claim = db.get(Claim, claim_id)

    if claim is None:
        raise HTTPException(status_code=404, detail="Claim not found")

    updates = claim_data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        if value is not None:
            setattr(claim, field, value)

    db.commit()
    db.refresh(claim)

    return claim


@app.delete("/claims/{claim_id}", status_code=204)
def delete_claim(claim_id: int, db: Session = Depends(get_db)):
    claim = db.get(Claim, claim_id)

    if claim is None:
        raise HTTPException(status_code=404, detail="Claim not found")

    db.delete(claim)
    db.commit()
