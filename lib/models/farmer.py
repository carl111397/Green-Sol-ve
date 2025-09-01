from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from lib.db import Base

class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    location = Column(String)
    phone_number = Column(String)

    crops = relationship("Crop", back_populates="farmer")

    def __repr__(self):
        return f"<Farmer(id={self.id}, name='{self.name}', location='{self.location}')>"
