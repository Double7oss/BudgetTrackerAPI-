from sqlalchemy import Column, String, Integer, Enum

from app.models.Base import BaseModel
from sqlalchemy.dialects.postgresql import UUID
from app.models.enum import Languages, Currency



class User(BaseModel):
    
    __tablename__ = "users"
    
    fullName = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    jobeTitle = Column(String, nullable=False)
    defaultCurrency = Column(Enum(Currency), nullable=False)
    monthlyIncome = Column(Integer, nullable=False, default=0)
    startingBalance = Column(Integer, nullable=False, default=0)
    default_language = Column(Enum(Languages), nullable=False)
    phone_number = Column(String, nullable=False)
    date_birth = Column(String, nullable=False)
    
