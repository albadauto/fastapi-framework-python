
from sqlalchemy.orm import Session
from app.models.order_model import Order
from app.schemas.order_schema import OrderCreate
class OrderRepository:
    def create(db: Session, order_data: OrderCreate) -> Order:
        db_order = Order(description=order_data.description,
                         price=order_data.price, number_itens=order_data.number_itens)
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order
    
    def get(db: Session, order_id: int) -> Order:
        return db.query(Order).filter(Order.id == order_id).first()