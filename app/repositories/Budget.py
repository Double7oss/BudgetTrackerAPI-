from sqlalchemy.orm import Session
from uuid import UUID

from app.models.Budget import Budget
from app.schema.budget import BudgetCreate, BudgetUpdate


class BudgetRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, budget_id: UUID) -> Budget | None:
        return self.db.query(Budget).filter(Budget.id == budget_id).first()

    def get_by_user(self, user_id: UUID) -> list[Budget]:
        return self.db.query(Budget).filter(Budget.user_id == user_id).all()

    def get_by_category(self, category_id: UUID) -> list[Budget]:
        return self.db.query(Budget).filter(Budget.category_id == category_id).all()

    def create(self, data: BudgetCreate) -> Budget:
        budget = Budget(**data.model_dump())
        self.db.add(budget)
        self.db.commit()
        self.db.refresh(budget)
        return budget

    def update(self, budget_id: UUID, data: BudgetUpdate) -> Budget | None:
        budget = self.get_by_id(budget_id)
        if not budget:
            return None
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(budget, field, value)
        self.db.commit()
        self.db.refresh(budget)
        return budget

    def delete(self, budget_id: UUID) -> bool:
        budget = self.get_by_id(budget_id)
        if not budget:
            return False
        self.db.delete(budget)
        self.db.commit()
        return True
