from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

items: List[Item] = []



@app.get("/")
def read_items():
    return {"message": "Hello World"}

@app.get("/items/")
def read_items():
    return items

@app.post("/items/")
def create_item(item: Item):
    items.append(item)
    return item



