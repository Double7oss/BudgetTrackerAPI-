from app.schema.Base import BaseSchema, BaseResponse
from app.models.enum import CategoryType
from uuid import UUID


class CategoryBase(BaseSchema):
    name: str
    type: CategoryType
    user_id: UUID


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseSchema):
    name: str | None = None
    type: CategoryType | None = None


class CategoryResponse(CategoryBase, BaseResponse):
    class Config:
        from_attributes = True
