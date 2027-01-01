from fastapi import FastAPI
from menu import list_parts
from model import Products
from fastapi import HTTPException
from menu import get_parts
from menu import list_parts
from menu import low_stock
# app = FastAPI()
# @app.get("/")

# def First_API():
    
#     return {"message" : "ok"}


# # @app.get("/parts")
# # def items():
# #     return list_parts()




# @app.get("/parts")
# def record():
#     rows = list_parts()
#     result = []
#     for row in rows:
#         result.append({"supplier": row[0], "part": row[1], "quantity": row[2] })
#     return result


app = FastAPI()
@app.get("/")
def greet():
    return ("Welcome to Femidan Computers, nice to meet you")
products = [
    Products(id=1, name="phone",description="budget price", price=699.99, quantity=30),
    Products(id=2,name="laptop",description="gaming",price=999.99,quantity=15),
    Products(id=3, name="pen",description="blue ink pen", price=3.99, quantity=100),
    Products(id=4, name="table",description="A wooden table", price=199.99, quantity=20)
]
@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products: 
        if product.id == id:
            return product
        
    raise HTTPException (status_code= 404, detail= "Product not found")


@app.post("/product")
def add_product(product: Products): 
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Products):
    for i in range(len(products)):
        if products[i].id == id:
            if product.id != id:
                raise HTTPException(status_code=400, detail="id in URL and body must match")
            products[i] = product
            return "Product updated successfully"
    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/product")
def delete_product(id: int): 
    for i in range(len(products)): 
        if products[i].id == id:
            products.pop(i)
            return "Product Successfully deleted. "
    raise HTTPException (status_code= 404, detail= "Product not found")

@app.get("/get_parts/{part_id}")
def get_part(part_id: int):
    
    rows = get_parts(part_id)
    if rows:
        result = []
        for row in rows: 
            result.append({"supplier": row[0], "part": row[1], "quantity": row[2] })
        return result
    raise HTTPException(status_code=404 , detail="Part not found")

@app.get("/parts")
def get_all_parts():

    parts = list_parts()
    result = []
    
    
    for part in parts: 
        result.append({"part_id" : part[0], "supplier": part[1], "part": part[2], "quantity": part[3] })
    return result

@app.get("/parts/low")   
def stock_low(limit: int): 
    stock = low_stock(limit)
    
    result = []
    for sto in stock: 
        result.append({"part_id" : sto[0], "quantity": sto[1], "part": sto[2] })
    return result

    



