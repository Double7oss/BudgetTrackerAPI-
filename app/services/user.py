from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.User import UserRepository
from app.schema.user import UserUpdate


class UserService:

    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def get_by_id(self, user_id: UUID):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.repo.get_all(skip, limit)

    def update(self, user_id: UUID, data: UserUpdate):
        user = self.repo.update(user_id, data)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    def delete(self, user_id: UUID):
        deleted = self.repo.delete(user_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
