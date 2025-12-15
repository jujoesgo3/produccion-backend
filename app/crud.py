from sqlalchemy.orm import Session
from .models import ProductionMinute

def insert_minute(db: Session, plant_id, line_id, timestamp, counts):
    for class_name, count in counts.items():
        row = ProductionMinute(
            plant_id=plant_id,
            line_id=line_id,
            timestamp=timestamp,
            class_name=class_name,
            count=count
        )
        db.add(row)
    db.commit()

