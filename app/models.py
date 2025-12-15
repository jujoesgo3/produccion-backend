from sqlalchemy import Column, Integer, String, DateTime
from .database import Base

class ProductionMinute(Base):
    __tablename__ = "production_minute"

    id = Column(Integer, primary_key=True, index=True)
    plant_id = Column(String, index=True)
    line_id = Column(String, index=True)
    timestamp = Column(DateTime, index=True)
    class_name = Column(String)
    count = Column(Integer)

