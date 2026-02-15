from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import services, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/alerts", response_model=schemas.AlertResponse)
def create_alert(alert: schemas.AlertCreate, db: Session = Depends(get_db)):
    return services.create_alert(db, alert)

@router.get("/alerts", response_model=list[schemas.AlertResponse])
def read_alerts(db: Session = Depends(get_db)):
    return services.get_alerts(db)

@router.get("/health")
def health():
    return {"status": "healthy"}
