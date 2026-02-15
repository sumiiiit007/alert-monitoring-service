from sqlalchemy.orm import Session
from . import models, schemas

def create_alert(db: Session, alert: schemas.AlertCreate):
    db_alert = models.Alert(
        source=alert.source,
        severity=alert.severity,
        message=alert.message
    )
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert

def get_alerts(db: Session):
    return db.query(models.Alert).all()
