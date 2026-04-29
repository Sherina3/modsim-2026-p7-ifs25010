from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey
from datetime import datetime, timezone
from app.extensions import Base


class Bio(Base):
    __tablename__ = "bios"

    id = Column(Integer, primary_key=True)
    short_version = Column(Text)
    long_version = Column(Text)
    request_id = Column(Integer, ForeignKey("bio_requests.id"))
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
