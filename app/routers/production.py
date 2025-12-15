from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from ..database import SessionLocal
from ..schemas import IngestRequest
from ..crud import insert_minute
from ..models import ProductionMinute
from sqlalchemy import func

router = APIRouter(prefix="/api/production")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest/minute")
def ingest(data: IngestRequest, db: Session = Depends(get_db)):
    insert_minute(db, data.plant_id, data.line_id, data.timestamp, data.counts)
    return {"status": "ok"}

@router.get("/global")
def global_production(db: Session = Depends(get_db)):
    last_minute = db.query(func.max(ProductionMinute.timestamp)).scalar()

    rows = db.query(
        ProductionMinute.class_name,
        func.sum(ProductionMinute.count)
    ).filter(
        ProductionMinute.timestamp == last_minute
    ).group_by(ProductionMinute.class_name).all()

    return {
        "timestamp": last_minute,
        "by_class": {r[0]: r[1] for r in rows}
    }

