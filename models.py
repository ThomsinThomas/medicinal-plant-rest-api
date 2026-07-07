from sqlalchemy import Column, Integer, String, Text
from database import Base

class Plant(Base):
    __tablename__ = "plants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    scientific_name = Column(String(100), nullable=False)
    medicinal_use = Column(Text)