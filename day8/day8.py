import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException,Depends,Response,Query
from mysql.connector import Error,MySQLConnection
from pydantic import BaseModel,Field,ConfigDict,model_validator
from decimal import Decimal
from pathlib import Path
from typing import Annotated,Literal
import os

path = load_dotenv(Path(__file__).resolve().parent.parent / ".env",override=True)
print(path)
app = FastAPI(title="E-Commerce Product with Categories API -MYSQL")
#pydantic models
ProductName = Annotated[str,Field(min_length=2,max_length=50)]
Price = Annotated[Decimal,Field(gt=0,max_digits=10,decimal_places=2)]
Stock = Annotated[int,Field(ge=0)]
class ProductInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name : ProductName
    price: Price
    stock:Stock
    # category_id:int|None=Field(default=None,ge=1)
class Product(ProductInput):
    id:int
class ProductPatch(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name:ProductName | None=None
    price:Price |None=None
    stock: Stock|None=None
    #this will enforce patch body to have min 1 field
    @model_validator(mode='after')
    def validate_changes(self):
        changes = self.model_dump(exclude_unset=True)
        if not changes:
            raise ValueError('Provide at least one field to update')
        if any(value is None for value in changes.values()):
            raise ValueError('Updated fields cannot be null')
        return self
class Category(BaseModel):
    id:int
    name:str
class CatlogProduct(Product):
    category_id:int|None
    category_name :str|None
def get_db():
    try:
        connection = mysql.connector.connect(
            host = os.getenv('DB_HOST'),
            port = int(os.getenv('DB_PORT')),
            user = os.environ['DB_USER'],
            password = os.getenv('DB_PASSWORD'),
            database = os.getenv('DB_NAME')
        ) 
    except (Error,KeyError,ValueError) as exce:
        raise HTTPException(
            status_code=500,
            detail='database connection failed',
        ) from exce
    try:
        yield connection
    finally:
        connection.close()
Database = Annotated[MySQLConnection,Depends(get_db)]
print(Database)
CATALOG_SELECT = """
SELECT p.id,p.name,p.price,p.stock,p.category_id ,
c.name AS category_name
FROM products AS P
LEFT JOIN categories AS c ON p.category_id = c.id""".strip()
SORT_OPTIONS = {
    'id_asc':'p.id ASC',
    'price_asc' : 'p.price ASC,p.id ASC',
    'price_desc': 'p.price DESC,P.id ASC'
}
SortedOrder = Literal['id_asc','price_asc','price_Desc']
#find products
# print(SortedOrder)
def find_product(cursor,product_id:int):
    """Find Products"""
    cursor.execute(
        f"{CATALOG_SELECT} where p.id =%s",
        (product_id,)
    )
    product = cursor.fetchone()
    if product is None:
        raise HTTPException(status_code=404,
                            detail='Product not found')
    return product
#Category route
@app.get('/categories',response_model=list[Category])
def list_categories(db:Database):
    with db.cursor(dictionary=True) as cursor:
        cursor.execute('SELECT id,name from categories ORDER BY id')
        return cursor.fetchall()

@app.get('/products',response_model=list[CatlogProduct])
def list_products(db:Database,
                  category_id:Annotated[int|None,Query(ge=1)]=None,
                  q:Annotated[str|None,Query(min_length=1,
                  max_length=50)]=None,
                  max_price:Annotated[Decimal|None,Query(gt=0)]=None,
                  in_stock:bool|None=None,
                  sort:SortedOrder='id_asc',
                  page:Annotated[int,Query(ge=1)]=1,
                  page_size:Annotated[int,Query(ge=1,le=50)]=10,
    ):
    conditions = []
    values = []
    if category_id is not None:
        conditions.append("p.category_id=%s")
        values.append(category_id)
    if q is not None and q.strip():
        conditions.append('LOCATE(LOWER(%s),LOWER(p.name))>0')
        values.append(q.strip())
    if max_price is not None:
        conditions.append('p.price <=%s')
        values.append(max_price)
    if in_stock is not None:
        conditions.append('p.stock > 0' if in_stock else 'p.stock =0')
    sql = CATALOG_SELECT
    if conditions:
        sql += ' WHERE ' + ' AND '.join(conditions)
    offset = (page-1)*page_size
    sql += f" ORDER BY {SORT_OPTIONS[sort]} LIMIT %s OFFSET %s"
    values.extend([page_size,offset])
    with db.cursor(dictionary=True) as cursor:
        cursor.execute(sql,tuple(values))
        return cursor.fetchall()
@app.get('/products/{product_id}',response_model=CatlogProduct)
def get_product(product_id:int,db:Database):
    with db.cursor(dictionary=True) as cursor:
        return find_product(cursor,product_id)
@app.post("/products", response_model=CatlogProduct, status_code=201)
def create_product(data: ProductInput, db: Database):
    try:
        with db.cursor(dictionary=True) as cursor:
            cursor.execute(
                """
                INSERT INTO products (name, price, stock)
                VALUES (%s, %s, %s)
                """,
                (data.name, data.price, data.stock),
            )
            product_id = cursor.lastrowid

        db.commit()

        with db.cursor(dictionary=True) as cursor:
            return find_product(cursor, product_id)

    except mysql.connector.Error as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create product",
        ) from exc
def save_products(product_id:int,changes:dict,db:Database) -> Product:
    try:
        with db.cursor(dictionary=True,buffered=True) as cursor:
            cursor.execute("""SELECT id,name,price,stock 
                            FROM PRODUCTS
                            WHERE id = %s 
                            FOR UPDATE""",(product_id,),)
            current = cursor.fetchone()
            if current is None:
                raise HTTPException(status_code=404,
                                    detail="Product Not Found")
            updated = Product.model_validate({**current,**changes})
            cursor.execute(
                """UPDATE products
                SET name = %s,price=%s,stock=%s
                WHERE ID=%s""",(updated.name,updated.price,updated.stock,product_id),
            )
        db.commit()
        return updated
    except (mysql.connector.Error,HTTPException):
        db.rollback()
        raise
@app.put('/products/{product_id}',response_model=Product)
def replace_product(product_id:int,data:ProductInput,db:Database):
    return save_products(product_id,data.model_dump(),db)
@app.patch('/products/{product_id}',response_model=ProductInput)
def update_product(product_id:int,data:ProductInput,db:Database):
    changes = data.model_dump(exclude_unset=True)
    # if not changes:
    #     raise HTTPException(status_code=422,detail="Send atleast one field")
    # if any(value is None for value in changes.values()):
    #     raise HTTPException(status_code = 422,
    #                         detail="Omit field which you want to keep.updated fields cannot be null"
    #     )
    return save_products(product_id,changes,db)
@app.delete('/products/{product_id}',status_code=204)
def delete_products(product_id:int,db:Database):
    try:
        with db.cursor() as cursor:
            cursor.execute("DELETE FROM products where id=%s",(product_id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404,
                                    detail="Product not found")
        db.commit()
    except (mysql.connector.Error,HTTPException):
        db.rollback()
        raise
    return Response(status_code=204)
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app)