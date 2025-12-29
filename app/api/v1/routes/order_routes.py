from app.dependencies import database_dependencies
from fastapi import APIRouter, Depends, HTTPException
from app.services.order_service import OrderService
from app.schemas.order_schema import OrderCreate
from sqlalchemy.orm import Session
router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/")
def create_order(order: OrderCreate, db: Session = Depends(database_dependencies.get_db)):
    db_order = OrderService.create_order(db, order)
    if not db_order:
        raise HTTPException(status_code=400, detail="Order could not be created")
    return db_order


@router.get("/{order_id}")
def get_order(order_id: int, db: Session = Depends(database_dependencies.get_db)):
    db_order = OrderService.get_order(db, order_id)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order