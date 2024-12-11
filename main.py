# main.py
from fastapi import FastAPI
from data_models import Item
from typing import Optional

app = FastAPI()

# Simple in-memory storage
items_db = {}


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/greet/")
def greet(name: str = "Anonymous"):
    return {"message": f"Hello, {name}"}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    item = items_db.get(item_id)
    if not item:
        return {"error": "Item not found"}
    return {"id": item_id, "name": item.name, "description": item.description}


@app.post("/items/")
def create_item(item: Item):
    item_id = len(items_db) + 1
    items_db[item_id] = item
    return {"id": item_id}
