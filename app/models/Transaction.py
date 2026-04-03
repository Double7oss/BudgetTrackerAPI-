from sqlalchemy import Column, Float, Enum, ForeignKey, DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from app.models.Base import BaseModel
from app.models.enum import AccountType


class Transaction(BaseModel):
    
    __tablename__ = "transactions"
    
    amount = Column(Float, nullable=False)
    trans_type = Column(Enum(AccountType), nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey('categories.id'), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey('accounts.id'), nullable=False)
    date = Column(DateTime, nullable=False)
    description = Column(String, nullable=True)