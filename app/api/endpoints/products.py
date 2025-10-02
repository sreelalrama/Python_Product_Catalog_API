from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.db.session import get_db
from app.crud.product import product_crud
from app.api.schemas.product import ProductCreate, ProductRead, ProductUpdate, ProductListResponse
from app.core.auth import get_current_user

router = APIRouter()


@router.post(
    "/",
    response_model=ProductRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    dependencies=[Depends(get_current_user)]
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new product (Authentication required).
    
    - **name**: Product name (required)
    - **description**: Product description (optional)
    - **sku**: Stock Keeping Unit, must be unique (required)
    - **category**: Product category (required)
    - **price**: Product price, must be greater than 0 (required)
    - **stock_quantity**: Available stock quantity (required)
    
    The product will be created with is_active=True by default.
    """
    # Check if SKU already exists (including inactive products)
    existing_product = product_crud.get_by_sku(db, sku=product.sku, include_inactive=True)
    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Product with SKU '{product.sku}' already exists"
        )
    
    return product_crud.create(db=db, product=product)


@router.get(
    "/{product_id}",
    response_model=ProductRead,
    summary="Get a specific product"
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve a product by ID (Public access).
    
    Only returns active products. Inactive (soft-deleted) products will return 404.
    """
    product = product_crud.get(db=db, product_id=product_id, include_inactive=False)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    return product


@router.get(
    "/",
    response_model=ProductListResponse,
    summary="List all products with pagination and filtering"
)
def list_products(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Items per page"),
    category: Optional[str] = Query(None, description="Filter by category"),
    db: Session = Depends(get_db)
):
    """
    List all active products with pagination and optional category filtering (Public access).
    
    - **page**: Page number (default: 1)
    - **size**: Number of items per page (default: 10, max: 100)
    - **category**: Filter products by category (optional)
    
    Only returns active products. Inactive (soft-deleted) products are excluded.
    """
    skip = (page - 1) * size
    products, total = product_crud.get_multi(
        db=db,
        skip=skip,
        limit=size,
        category=category,
        include_inactive=False
    )
    
    return ProductListResponse(
        total=total,
        page=page,
        size=size,
        products=products
    )


@router.patch(
    "/{product_id}",
    response_model=ProductRead,
    summary="Update a product (including soft delete)",
    dependencies=[Depends(get_current_user)]
)
def update_product(
    product_id: int,
    product_update: ProductUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a product by ID (Authentication required).
    
    Only provided fields will be updated. This endpoint can be used for:
    - Updating product details (name, price, stock, etc.)
    - Soft deleting a product by setting is_active=false
    - Reactivating a product by setting is_active=true
    
    Example for soft delete:
    ```json
    {
      "is_active": false
    }
    ```
    
    Example for reactivation:
    ```json
    {
      "is_active": true
    }
    ```
    """
    # Check if product exists (allow updating inactive products for reactivation)
    existing_product = product_crud.get(db=db, product_id=product_id, include_inactive=True)
    if not existing_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    
    product = product_crud.update(db=db, product_id=product_id, product_update=product_update)
    return product


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a product (soft delete)",
    dependencies=[Depends(get_current_user)]
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """
    Soft delete a product by ID (Authentication required).
    
    This sets is_active=false rather than permanently removing the product.
    The product will no longer appear in GET requests.
    
    To reactivate, use PATCH with {"is_active": true}.
    
    Returns 204 No Content on success.
    Returns 404 if product not found.
    """
    product = product_crud.soft_delete(db=db, product_id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    return None