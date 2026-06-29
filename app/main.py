from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.product import router as product_router
from app.routes.cart import router as cart_router
from app.routes.order import router as order_router
from app.routes.payment import router as payment_router

# Create Database Tables
Base.metadata.create_all(bind=engine)

# Create FastAPI App
app = FastAPI(
    title="E-Commerce Order Management API",
    description="FastAPI E-Commerce Backend with JWT Authentication",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(payment_router)

# Home Route
@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to E-Commerce Order Management System",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# Health Check
@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "OK",
        "message": "Application is running successfully"
    }