from unicodedata import name
from pydantic import BaseModel
from fastapi import APIRouter
from sqlalchemy import text
from database.productDB import engine

router = APIRouter()

class Product(BaseModel):
    id: int
    name: str
    category: str
    price: float
    rating: float
    stock: int
 
@router.get("/products")
async def get_products():
    try:
           with engine.begin() as conn:  
            result = conn.execute(text('''SELECT * FROM products'''))
            rows = result.fetchall()
           return {"products": [dict(row._mapping) for row in rows]}
    except Exception as e:
        return {"message": f"Error retrieving products: {str(e)}"}
     

@router.post("/products/create")
async def create_product(product: Product):
    try:
       with engine.begin() as conn:  
        conn.execute(text('''
            INSERT INTO products ( id, name, category, price, rating, stock) VALUES (:id, :name, :category, :price, :rating, :stock)
        '''), product.model_dump())
       return {"message": "Product created successfully."}
    except Exception as e:
        return {"message": f"Error creating product: {str(e)}"}


@router.get("/products/{product_id}")
async def get_product(product_id: int):
    try:
        with engine.begin() as conn:
            result = conn.execute(text('''SELECT * FROM products WHERE id = :id'''), {"id": product_id})
            row = result.fetchone()
        if row:
            return {"product": dict(row._mapping)}
        else:
            return {"message": "Product not found."}
    except Exception as e:
        return {"message": f"Error retrieving product: {str(e)}"}
