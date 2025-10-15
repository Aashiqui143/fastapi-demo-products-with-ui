from fastapi import FastAPI
from models import Product 
import sqlalchemy as sql
from database import session

# username = 'root'
# password = 'Aashiqui@143#Sql'
# host = 'localhost'
# database_name = 'Product_Inventory'

# # Create the connection string
# connection_string = f"mysql+pymysql://{username}:{password}@{host}/{database_name}"

app = FastAPI()

@app.get("/")
def greet():
    print("Hi")
    return "Hi uvicorn"

products = [
    Product(id = 1,name = "phone", description = "Android", price = 20000, quantity = 4),
    Product(id  = 2,name = "Pen",description = "Reynolds", price = 5, quantity = 5),
    Product(id  = 5,name = "Pencil",description = "apsara", price = 45, quantity = 555),
    Product(id  = 9,name = "laptop",description = "lenovo", price = 500000, quantity = 15),
]

jsonData = {
    "pen" : "Reynolds",
    "Pencil" : "Apsara"
}
@app.get("/products")
def get_all_products():
    #return "All Products"
    #return jsonData
    #conn = sql.create_engine(connection_string)
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for item in products:
        if item.id == id:
            return item
    return "Product not found"


@app.post("/product")
def add_product(product: Product):
    for item in products:
        if item.id == product.id:
            return "A product already exists with this id"
    products.append(product)
    return product

@app.put("/product/{Product}")
def update_product_details(item: Product):
    for product in products:
        if product.id == item.id :
            product.name = item.name
            product.description = item.description
            product.price = item.price
            product.quantity = item.quantity
            return "product updated successfully."
    
    return "There is no such product to update"

@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "Products deleted successfully."
    return "No such product is found to delete it."


#greet(