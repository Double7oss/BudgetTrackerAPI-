from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.Transaction import TransactionRepository
from app.repositories.Account import AccountRepository
from app.repositories.Category import CategoryRepository
from app.schema.transaction import TransactionCreate, TransactionUpdate


class TransactionService:

    def __init__(self, db: Session):
        self.repo = TransactionRepository(db)
        self.account_repo = AccountRepository(db)
        self.category_repo = CategoryRepository(db)

    def _validate_ownership(self, data_account_id: UUID, data_category_id: UUID, user_id: UUID):
        account = self.account_repo.get_by_id(data_account_id)
        if not account or account.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid account")

        category = self.category_repo.get_by_id(data_category_id)
        if not category or category.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid category")

    def get_by_id(self, transaction_id: UUID, user_id: UUID):
        transaction = self.repo.get_by_id(transaction_id)
        if not transaction:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
        account = self.account_repo.get_by_id(transaction.account_id)
        if not account or account.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your transaction")
        return transaction

    def get_by_account(self, account_id: UUID, user_id: UUID):
        account = self.account_repo.get_by_id(account_id)
        if not account or account.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid account")
        return self.repo.get_by_account(account_id)

    def create(self, data: TransactionCreate, user_id: UUID):
        self._validate_ownership(data.account_id, data.category_id, user_id)
        return self.repo.create(data)

    def update(self, transaction_id: UUID, data: TransactionUpdate, user_id: UUID):
        transaction = self.get_by_id(transaction_id, user_id)  # ownership check
        if data.account_id or data.category_id:
            self._validate_ownership(
                data.account_id or transaction.account_id,
                data.category_id or transaction.category_id,
                user_id,
            )
        return self.repo.update(transaction_id, data)

    def delete(self, transaction_id: UUID, user_id: UUID):
        self.get_by_id(transaction_id, user_id)  # ownership check
        self.repo.delete(transaction_id)
