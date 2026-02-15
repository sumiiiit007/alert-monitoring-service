from pydantic import BaseModel
from datetime import datetime

class AlertCreate(BaseModel):
    source: str
    severity: str
    message: str

class AlertResponse(BaseModel):
    id: int
    source: str
    severity: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True
