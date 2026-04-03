from sqlalchemy import Column, String, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from app.models.Base import BaseModel
from app.models.enum import CategoryType


class Category(BaseModel):
    
    __tablename__ = "categories"
    
    name = Column(String, nullable=False)
    type = Column(Enum(CategoryType), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=False)