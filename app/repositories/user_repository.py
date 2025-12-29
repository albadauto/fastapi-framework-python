
from app.models.user_model import User
from app.schemas.user_schema import UserCreate
from sqlalchemy.orm import Session
class UserRepository:
    def create(db: Session, user: UserCreate) -> User:
        db_user = User(username=user.username, email=user.email, created_at=user.created_at)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user