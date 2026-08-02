from fastapi import FastAPI, HTTPException
from typing import Optional

import storage
import webhook
from models import(
    Category, CategoryCreate, Product, ProductCreate, ProductUpdate, StockAdjust
)

app = FastAPI(title="Inventory API")

@app.post("/categories", response_model=Category, status_code=201)
def create_category(payload: CategoryCreate):
    categories= storage.load_categories()

    new_category = Category(
        id=storage.get_next_id(categories),
        name=payload.name,
        description=payload.description
    )

    categories.append(new_category.model_dump())
    storage.save_categories(categories)
    return new_category

@app.get("/categories", response_model=list[Category])
def list_categories():
    return storage.load_categories()

@app.get("/categories/{category_id}", response_model=Category)
def get_category(category_id: int):
    categories = storage.load_categories()
    for cat in categories:
        if cat["id"] == category_id:
            return cat
    raise HTTPException(status_code=404, detail="Category Not Found")

@app.delete("/categories/{category_id}", status_code=204)
def delete_category(category_id: int):
    categories = storage.load_categories()
    products = storage.load_products()

    linked_products = [p for p in products if p["category_id"] == category_id]
    if linked_products:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot delete category: {len(linked_products)} product(s) still linked to it."
        )
    
    updated = [c for c in categories if c["id"] != category_id]
    if len(updated) == len(categories):
        raise HTTPException(status_code=404, detail="Category not found")

    storage.save_categories(updated)
    return None
@app.post("/products", response_model=Product, status_code=201)
def create_product(payload: ProductCreate):
    categories = storage.load_categories()
    if not any(c["id"] == payload.category_id for c in categories):
        raise HTTPException(status_code=400, detail="category_id does not exist")

    products = storage.load_products()
    new_product = Product(
        id=storage.get_next_id(products),
        **payload.model_dump()
    )

    products.append(new_product.model_dump())
    storage.save_products(products)
    return new_product

@app.get("/products/low_stock", response_model=list[Product])
def get_low_stock_products():
    products = storage.load_products()
    return [p for p in products if p["quantity"] <= p["low_stock_threshold"]]

@app.get("/products", response_model=list[Product])
def list_products(category: Optional[str] = None):
    products = storage.load_products()

    if category is None:
        return products

    categories = storage.load_categories()
    matched = next(
    (c for c in categories if c["name"].lower() == category.lower()),
    None
    )
    if matched is None:
        return[]

    return [p for p in products if p["category_id"] ==matched["id"]]

@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    products = storage.load_products()
    for p in products:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, payload: ProductUpdate):
    products = storage.load_products()

    for i, p in enumerate(products):
        if p["id"] == product_id:
            updates = payload.model_dump(exclude_unset=True)
            p.update(updates)
            products[i] = p
            storage.save_products(products)
            return p

    raise HTTPException(status_code=404, detail="Product not found")

@app.patch("/products/{product_id}/stock", response_model=Product)
def adjust_stock(product_id:int, payload: StockAdjust):
    products = storage.load_products()

    for i, p in enumerate(products):
        if p["id"] == product_id:
            new_quantity = p["quantity"] + payload.change
            if new_quantity < 0:
                raise HTTPException(
                    status_code=400,
                    detail="Stock cannot go below 0"
                )
            p["quantity"] = new_quantity
            products[i] = p
            storage.save_products(products)

            if p["quantity"] <= p ["low stock threshold"]:
                webhook.notify_low_stock(p)
            return p
        
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    products = storage.load_products()
    updated = [p for p in products if p["id"] != product_id]

    if len(updated) == len(products):
        raise HTTPException(status_code=404, detail="Product not found")

    storage.save_products(updated)
    return None

