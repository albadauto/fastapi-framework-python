from pydantic import BaseModel

class OrderCreate(BaseModel):
    description: str
    price: str
    number_itens: int
    
    class Config:
        orm_mode = True 