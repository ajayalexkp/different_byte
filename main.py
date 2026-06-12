from typing import Optional
from fastapi import FastAPI, HTTPException
from schemas import ContactFormCreate

app = FastAPI()

# Simple in-memory "database"
items_db = {}
next_id = 1


@app.post("/items/")
def create_item(item: ContactFormCreate):
    global next_id
    item_id = next_id
    items_db[item_id] = item
    next_id += 1
    return {"item_id": item_id, "item": item}


@app.get("/items/")
def read_items():
    return {"items": items_db}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    item = items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": item, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: ContactFormCreate):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = item
    return {"item_id": item_id, "item": item}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"item_id": item_id, "deleted": True}