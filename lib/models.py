from sqlalchemy import Column, Integer, String
from lib.db.base import Base

class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    season = Column(String(50), nullable=False)
    yield_estimate = Column(Integer)

    def __repr__(self):
        return f"<Crop(name={self.name}, season={self.season}, yield_estimate={self.yield_estimate})>"
