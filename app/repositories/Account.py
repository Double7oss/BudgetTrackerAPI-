from sqlalchemy.orm import Session
from uuid import UUID

from app.models.Account import Account
from app.schema.account import AccountCreate, AccountUpdate


class AccountRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, account_id: UUID) -> Account | None:
        return self.db.query(Account).filter(Account.id == account_id).first()

    def get_by_user(self, user_id: UUID) -> list[Account]:
        return self.db.query(Account).filter(Account.user_id == user_id).all()

    def create(self, data: AccountCreate) -> Account:
        account = Account(**data.model_dump())
        self.db.add(account)
        self.db.commit()
        self.db.refresh(account)
        return account

    def update(self, account_id: UUID, data: AccountUpdate) -> Account | None:
        account = self.get_by_id(account_id)
        if not account:
            return None
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(account, field, value)
        self.db.commit()
        self.db.refresh(account)
        return account

    def delete(self, account_id: UUID) -> bool:
        account = self.get_by_id(account_id)
        if not account:
            return False
        self.db.delete(account)
        self.db.commit()
        return True
