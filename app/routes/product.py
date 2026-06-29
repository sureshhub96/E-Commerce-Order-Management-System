from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.utils.role_checker import admin_only

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from app.services.product_service import (
    create_product,
    get_products,
    get_product,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/api/v1/products",
    tags=["Products"]
)


# ==========================
# Create Product (Admin)
# ==========================

@router.post(
    "/",
    response_model=ProductResponse
)
def add_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return create_product(db, product)


# ==========================
# Get All Products
# ==========================

@router.get("/")
def read_products(
    category: str | None = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db)
):
    return get_products(
        db=db,
        category=category,
        page=page,
        limit=limit
    )


# ==========================
# Get Product By ID
# ==========================

@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def read_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_product(
        db,
        product_id
    )


# ==========================
# Update Product (Admin)
# ==========================

@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def edit_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return update_product(
        db,
        product_id,
        product
    )


# ==========================
# Soft Delete Product
# ==========================

@router.delete("/{product_id}")
def remove_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return delete_product(
        db,
        product_id
    )