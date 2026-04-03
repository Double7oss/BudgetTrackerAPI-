from sqlalchemy import Column, ForeignKey, String, Integer, Float, Enum
from sqlalchemy.dialects.postgresql import UUID
from app.models.Base import BaseModel
from app.models.enum import AccountType


class Account(BaseModel):
    
    __tablename__ = "accounts"
    
    account_name = Column(String, nullable=False)
    account_type = Column(Enum(AccountType), nullable=False)
    account_balance = Column(Float, nullable=False, default=0.0)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=False)