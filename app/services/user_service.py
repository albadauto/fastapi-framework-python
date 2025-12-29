from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate
from sqlalchemy.orm import Session

class UserService:
    @staticmethod
    def create_user(db: Session, user_create: UserCreate):
        return UserRepository.create(db, user_create)
    
    @staticmethod
    def get_user(db: Session, user_id: int):
        return UserRepository.get(db, user_id)