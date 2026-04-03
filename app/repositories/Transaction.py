from sqlalchemy.orm import Session
from uuid import UUID

from app.models.Transaction import Transaction
from app.schema.transaction import TransactionCreate, TransactionUpdate


class TransactionRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, transaction_id: UUID) -> Transaction | None:
        return self.db.query(Transaction).filter(Transaction.id == transaction_id).first()

    def get_by_account(self, account_id: UUID) -> list[Transaction]:
        return self.db.query(Transaction).filter(Transaction.account_id == account_id).all()

    def get_by_category(self, category_id: UUID) -> list[Transaction]:
        return self.db.query(Transaction).filter(Transaction.category_id == category_id).all()

    def create(self, data: TransactionCreate) -> Transaction:
        transaction = Transaction(**data.model_dump())
        self.db.add(transaction)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction

    def update(self, transaction_id: UUID, data: TransactionUpdate) -> Transaction | None:
        transaction = self.get_by_id(transaction_id)
        if not transaction:
            return None
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(transaction, field, value)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction

    def delete(self, transaction_id: UUID) -> bool:
        transaction = self.get_by_id(transaction_id)
        if not transaction:
            return False
        self.db.delete(transaction)
        self.db.commit()
        return True
