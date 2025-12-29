from app.core.database import Base
from sqlalchemy import Column, Integer, String, DateTime

class Order(Base):
    __tablename__ = 'order'

    id = Column(Integer, primary_key=True)
    description = Column(String(50), unique=True, nullable=False)
    price = Column(String(120), unique=True, nullable=False)
    number_itens = Column(Integer, nullable=False)
    
    def __init__(self, description: str, price: str, number_itens: int):
        self.description = description
        self.price = price
        self.number_itens = number_itens
        