from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.extensions import Base


class BioRequest(Base):
    __tablename__ = "bio_requests"

    id = Column(Integer, primary_key=True)
    name = Column(String(150))
    profession = Column(String(150))
    experience = Column(String(500))
    skills = Column(String(300))
    tone = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
