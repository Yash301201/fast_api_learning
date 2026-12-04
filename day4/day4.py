
'''
Product Search, Sorting, Filtering, Pagination
Search by name q=mouse when searching for products named mouse
'''

from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field
from typing import Annotated, Literal
from itertools import count
import uvicorn

app = FastAPI(title="E-commerce API")

product_ids = count(1)


class ProductInput(BaseModel):
    name: str = Field(min_length=5)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


class Product(ProductInput):
    id: int


products: dict[int, Product] = {}


@app.get("/")
def home():
    return {"message": "Welcome to E-Commerce API"}


@app.get('/products')
def list_products(
    q: Annotated[str | None, Query(min_length=2)] = None,
    max_price: Annotated[float | None, Query(ge=0)] = None,
    in_Stock: bool | None = None,
    sort: Literal['price_asc', 'price_desc'] | None = None,
    page_size: Annotated[int, Query(ge=1, le=10)] = 10,
    page: Annotated[int, Query(ge=1)] = 1,
):

    results = list(products.values())

    if q is not None:
        search = q.casefold()
        results = [
            product for product in results
            if search in product.name.casefold()
        ]

    if max_price is not None:
        results = [
            product for product in results
            if product.price <= max_price
        ]

    if in_Stock is not None:
        results = [
            product for product in results
            if (product.stock > 0) == in_Stock
        ]

    if sort is not None:
        results.sort(
            key=lambda product: product.price,
            reverse=sort == "price_desc",
        )

    start = (page - 1) * page_size

    return results[start:start + page_size]


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return products[product_id]


@app.post(
    '/products',
    response_model=Product,
    status_code=status.HTTP_201_CREATED
)
def create_product(data: ProductInput):

    new_product = Product(
        id=next(product_ids),
        **data.model_dump()
    )

    products[new_product.id] = new_product

    return new_product


@app.put("/products/{product_id}", response_model=Product)
def replace_product(product_id: int, data: ProductInput):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    updated_product = Product(
        id=product_id,
        **data.model_dump()
    )

    products[product_id] = updated_product

    return updated_product


if __name__ == "__main__":
    uvicorn.run(app)