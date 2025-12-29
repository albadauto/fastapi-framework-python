from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.user_schema import UserCreate
from app.services.user_service import UserService
from app.dependencies.database_dependencies import get_db
router = APIRouter()
     
@router.post("/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = UserService.create_user(db, user)
    if not db_user:
        raise HTTPException(status_code=400, detail="User could not be created")
    return db_user