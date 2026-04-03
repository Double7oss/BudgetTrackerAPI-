from sqlalchemy import Column, String, Float, Enum, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.models.Base import BaseModel
from app.models.enum import Period


class Budget(BaseModel):
    
    __tablename__ = "budgets"
    
    amount_limit = Column(Float, nullable=False)
    period = Column(Enum(Period), nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey('categories.id'), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=False)