from app.repositories.order_repository import OrderRepository
class OrderService:
    
    @staticmethod
    def create_order(db, order_data):
        return OrderRepository.create(db, order_data)
    
    @staticmethod
    def get_order(db, order_id):    
        return OrderRepository.get(db, order_id)