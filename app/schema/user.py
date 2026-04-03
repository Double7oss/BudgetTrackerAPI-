from app.models.enum import Languages, Currency
from app.schema.Base import BaseSchema, BaseResponse




class UserBase(BaseSchema):
    fullName: str
    email: str
    jobeTitle: str
    defaultCurrency: Currency
    monthlyIncome: int
    startingBalance: int
    default_language: Languages
    phone_number: str
    date_birth: str


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseSchema):
    fullName: str | None = None
    email: str | None = None
    jobeTitle: str | None = None
    defaultCurrency: Currency | None = None
    monthlyIncome: int | None = None
    startingBalance: int | None = None
    default_language: Languages | None = None
    phone_number: str | None = None
    date_birth: str | None = None


class UserResponse(UserBase, BaseResponse):
    class Config:
        from_attributes = True
