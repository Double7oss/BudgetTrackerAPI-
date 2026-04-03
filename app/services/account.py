from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.Account import AccountRepository
from app.schema.account import AccountCreate, AccountUpdate


class AccountService:

    def __init__(self, db: Session):
        self.repo = AccountRepository(db)

    def get_by_id(self, account_id: UUID, user_id: UUID):
        account = self.repo.get_by_id(account_id)
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
        if account.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your account")
        return account

    def get_all_by_user(self, user_id: UUID):
        return self.repo.get_by_user(user_id)

    def create(self, data: AccountCreate, user_id: UUID):
        data.user_id = user_id
        return self.repo.create(data)

    def update(self, account_id: UUID, data: AccountUpdate, user_id: UUID):
        self.get_by_id(account_id, user_id)  # ownership check
        account = self.repo.update(account_id, data)
        return account

    def delete(self, account_id: UUID, user_id: UUID):
        self.get_by_id(account_id, user_id)  # ownership check
        self.repo.delete(account_id)
