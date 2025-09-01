from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from lib.db import Base

class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    type = Column(String)
    farmer_id = Column(Integer, ForeignKey("farmers.id"))

    farmer = relationship("Farmer", back_populates="crops")

    def __repr__(self):
        return f"<Crop(id={self.id}, name='{self.name}', type='{self.type}', farmer_id={self.farmer_id})>"
