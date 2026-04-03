from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.Budget import BudgetRepository
from app.repositories.Category import CategoryRepository
from app.schema.budget import BudgetCreate, BudgetUpdate


class BudgetService:

    def __init__(self, db: Session):
        self.repo = BudgetRepository(db)
        self.category_repo = CategoryRepository(db)

    def _validate_category(self, category_id: UUID, user_id: UUID):
        category = self.category_repo.get_by_id(category_id)
        if not category or category.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid category")

    def get_by_id(self, budget_id: UUID, user_id: UUID):
        budget = self.repo.get_by_id(budget_id)
        if not budget:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found")
        if budget.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your budget")
        return budget

    def get_all_by_user(self, user_id: UUID):
        return self.repo.get_by_user(user_id)

    def create(self, data: BudgetCreate, user_id: UUID):
        self._validate_category(data.category_id, user_id)
        data.user_id = user_id
        return self.repo.create(data)

    def update(self, budget_id: UUID, data: BudgetUpdate, user_id: UUID):
        budget = self.get_by_id(budget_id, user_id)  # ownership check
        if data.category_id:
            self._validate_category(data.category_id, user_id)
        return self.repo.update(budget_id, data)

    def delete(self, budget_id: UUID, user_id: UUID):
        self.get_by_id(budget_id, user_id)  # ownership check
        self.repo.delete(budget_id)
