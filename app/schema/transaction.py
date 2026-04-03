from app.schema.Base import BaseSchema, BaseResponse
from app.models.enum import AccountType
from uuid import UUID
from datetime import datetime


class TransactionBase(BaseSchema):
    amount: float
    trans_type: AccountType
    category_id: UUID
    account_id: UUID
    date: datetime
    description: str | None = None


class TransactionCreate(TransactionBase):
    pass


class TransactionUpdate(BaseSchema):
    amount: float | None = None
    trans_type: AccountType | None = None
    category_id: UUID | None = None
    account_id: UUID | None = None
    date: datetime | None = None
    description: str | None = None


class TransactionResponse(TransactionBase, BaseResponse):
    class Config:
        from_attributes = True
