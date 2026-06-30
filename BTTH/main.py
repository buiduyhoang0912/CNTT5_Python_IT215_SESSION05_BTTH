from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel , Field
app = FastAPI(
    title="Nguyen Hoang An",
    version="1.1.1"
)
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class them(BaseModel) :
    name : str = Field(...,min_length=1)
    price : float = Field(...,gt=0)

@app.post('/products')
def add(a:them) :
    new = {
        "id" : len(products) + 1 ,
        "name" : a.name ,
        "price" : a.price
    }
    products.append(new)
    return new

@app.get("/products") 
def hienthi():
    return products

@app.delete("/products/{product_id}")
def xoa(product_id : int) :
    flag = True 
    for i in products :
        if i["id"] == product_id :
            flag = False
            products.remove(i)
    if flag :
        return HTTPException(
            status_code= 400 ,
            detail="Product not found"
        )
    else : 
        return {
            "message" : "Da xoa thanh cong"
        }
    

    
    