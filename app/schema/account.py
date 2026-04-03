from app.schema.Base import BaseSchema, BaseResponse
from app.models.enum import AccountType
from uuid import UUID


class AccountBase(BaseSchema):
    account_name: str
    account_type: AccountType
    account_balance: float
    user_id: UUID


class AccountCreate(AccountBase):
    pass


class AccountUpdate(BaseSchema):
    account_name: str | None = None
    account_type: AccountType | None = None
    account_balance: float | None = None


class AccountResponse(AccountBase, BaseResponse):
    class Config:
        from_attributes = True
