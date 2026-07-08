#Định nghĩa theo orm
from database import Base
from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer,String ,Boolean

class Parking(Base):
    __tablename__ = 'parking'
    id = Column(Integer, primary_key=True, autoincrement=True)
    slot_code = Column(String(50), nullable=False, unique=True)
    zone_name = Column(String(255), nullable=False)
    max_weight = Column(Integer, nullable=False)
    is_available = Column(Boolean, default=True, nullable=True)
    
class ParkingCreate(BaseModel):
    slot_code : str
    zone_name: str= Field(min_length=3)
    max_weight: int = Field(gt=0)
    is_available: bool