from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.Category import CategoryRepository
from app.schema.category import CategoryCreate, CategoryUpdate


class CategoryService:

    def __init__(self, db: Session):
        self.repo = CategoryRepository(db)

    def get_by_id(self, category_id: UUID, user_id: UUID):
        category = self.repo.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        if category.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your category")
        return category

    def get_all_by_user(self, user_id: UUID):
        return self.repo.get_by_user(user_id)

    def create(self, data: CategoryCreate, user_id: UUID):
        data.user_id = user_id
        return self.repo.create(data)

    def update(self, category_id: UUID, data: CategoryUpdate, user_id: UUID):
        self.get_by_id(category_id, user_id)  # ownership check
        return self.repo.update(category_id, data)

    def delete(self, category_id: UUID, user_id: UUID):
        self.get_by_id(category_id, user_id)  # ownership check
        self.repo.delete(category_id)
