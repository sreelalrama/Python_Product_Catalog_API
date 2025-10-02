from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional, List
from app.db.models.product import Product
from app.api.schemas.product import ProductCreate, ProductUpdate


class ProductCRUD:
    @staticmethod
    def create(db: Session, product: ProductCreate) -> Product:
        db_product = Product(**product.model_dump())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
    
    @staticmethod
    def get(db: Session, product_id: int, include_inactive: bool = False) -> Optional[Product]:
        """
        Get a single product by ID.
        By default, only returns active products unless include_inactive=True.
        """
        query = db.query(Product).filter(Product.id == product_id)
        
        if not include_inactive:
            query = query.filter(Product.is_active == True)
        
        return query.first()
    
    @staticmethod
    def get_by_sku(db: Session, sku: str, include_inactive: bool = False) -> Optional[Product]:
        """
        Get a product by SKU.
        By default, only returns active products unless include_inactive=True.
        """
        query = db.query(Product).filter(Product.sku == sku)
        
        if not include_inactive:
            query = query.filter(Product.is_active == True)
        
        return query.first()
    
    @staticmethod
    def get_multi(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        include_inactive: bool = False
    ) -> tuple[List[Product], int]:
        """
        Get multiple products with pagination and filtering.
        By default, only returns active products unless include_inactive=True.
        """
        query = db.query(Product)
        
        # Filter out inactive products by default
        if not include_inactive:
            query = query.filter(Product.is_active == True)
        
        # Apply category filter if provided
        if category:
            query = query.filter(Product.category == category)
        
        total = query.count()
        products = query.offset(skip).limit(limit).all()
        
        return products, total
    
    @staticmethod
    def update(db: Session, product_id: int, product_update: ProductUpdate) -> Optional[Product]:
        """
        Update a product. Can update any field including is_active (for soft delete).
        """
        db_product = db.query(Product).filter(Product.id == product_id).first()
        
        if not db_product:
            return None
        
        update_data = product_update.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(db_product, field, value)
        
        db.commit()
        db.refresh(db_product)
        return db_product
    
    @staticmethod
    def soft_delete(db: Session, product_id: int) -> Optional[Product]:
        """
        Soft delete a product by setting is_active to False.
        This is a convenience method, but you can also use update() with is_active=False.
        """
        db_product = db.query(Product).filter(Product.id == product_id).first()
        
        if not db_product:
            return None
        
        db_product.is_active = False
        db.commit()
        db.refresh(db_product)
        return db_product
    
    @staticmethod
    def delete(db: Session, product_id: int) -> bool:
        """
        Hard delete a product (permanently removes from database).
        Use with caution - soft_delete() is recommended instead.
        """
        db_product = db.query(Product).filter(Product.id == product_id).first()
        
        if not db_product:
            return False
        
        db.delete(db_product)
        db.commit()
        return True


product_crud = ProductCRUD()