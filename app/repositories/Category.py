from sqlalchemy.orm import Session
from uuid import UUID

from app.models.Category import Category
from app.schema.category import CategoryCreate, CategoryUpdate


class CategoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: UUID) -> Category | None:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_by_user(self, user_id: UUID) -> list[Category]:
        return self.db.query(Category).filter(Category.user_id == user_id).all()

    def create(self, data: CategoryCreate) -> Category:
        category = Category(**data.model_dump())
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def update(self, category_id: UUID, data: CategoryUpdate) -> Category | None:
        category = self.get_by_id(category_id)
        if not category:
            return None
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(category, field, value)
        self.db.commit()
        self.db.refresh(category)
        return category

    def delete(self, category_id: UUID) -> bool:
        category = self.get_by_id(category_id)
        if not category:
            return False
        self.db.delete(category)
        self.db.commit()
        return True
