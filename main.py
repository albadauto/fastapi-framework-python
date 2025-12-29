from fastapi import FastAPI
from app.api.v1.routes import user_routes, order_routes

app = FastAPI(title="My API", version="1.0.0")

app.include_router(user_routes.router, prefix="/api/v1/users", tags=["users"])
app.include_router(order_routes.router, prefix="/api/v1/orders", tags=["orders"])