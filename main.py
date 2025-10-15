from fastapi import FastAPI,Depends
from models import Product 
from sqlalchemy import engine,select,func
from database import session,engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
database_models.Base.metadata.create_all(engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware, 
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)

@app.get("/")
def greet():
    print("Hi")
    return "Hi uvicorn"

products = [
    Product(id = 1,name = "phone", description = "Android", price = 20000, quantity = 4),
    Product(id  = 2,name = "Pen",description = "Reynolds", price = 5, quantity = 5),
    Product(id  = 5,name = "Pencil",description = "apsara", price = 45, quantity = 555),
    Product(id  = 9,name = "laptop",description = "lenovo", price = 500000, quantity = 25),
]

def init_db():
    db = session()
    # count = db.query(database_models.Product).count
    # Build the statement to count all rows from the Product table
    statement = select(func.count()).select_from(database_models.Product)
    
    # Execute the statement and get the single scalar result
    count = db.scalar(statement)
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
    db.commit()


init_db() # This initializes to upload data into DB

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):

    #conn = sql.create_engine(connection_string)
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    # for item in products:
    #     if item.id == id:
    #         return item

    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    
    return "Product not found"


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == product.id).first()
        if db_product:
            return "A product already exists with this id"
        db.add(database_models.Product(**product.model_dump()))
        db.commit()
        return "Product has been added."
    #products.append(product)
    #return product

@app.put("/products/{Product}")
def update_product_details(item: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == item.id).first()
    if db_product:
        try:
            db_product.name = item.name
            db_product.description = item.description
            db_product.price = item.price
            db_product.quantity = item.quantity
            db.commit()
            return "product updated successfully."
        except Exception as e:
            return f"Something went wrong - {e}"

    # for product in products:
    #     if product.id == item.id :
    #         product.name = item.name
    #         product.description = item.description
    #         product.price = item.price
    #         product.quantity = item.quantity
    #         return "product updated successfully."
    else:
        return f"There is no such product with id - {item.id}, to update"

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id==id:
    #         del products[i]
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        try:
            db.delete(db_product)
            db.commit()
            return "Product got deleted successfully."
        except Exception as e:
            return f"Something went wrong while deleting this {id} - {e}"
    else: 
        return f"{id} - No such product id is found to delete it."


#greet()