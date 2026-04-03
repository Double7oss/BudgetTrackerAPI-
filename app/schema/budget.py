from app.schema.Base import BaseSchema, BaseResponse
from app.models.enum import Period
from uuid import UUID
from datetime import datetime


class BudgetBase(BaseSchema):
    amount_limit: float
    period: Period
    start_date: datetime
    end_date: datetime
    category_id: UUID
    user_id: UUID


class BudgetCreate(BudgetBase):
    pass


class BudgetUpdate(BaseSchema):
    amount_limit: float | None = None
    period: Period | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    category_id: UUID | None = None


class BudgetResponse(BudgetBase, BaseResponse):
    class Config:
        from_attributes = True
