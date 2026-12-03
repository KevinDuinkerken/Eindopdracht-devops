from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    playtime: int

# Tijdelijke database
items = {
    1: Item(name="Ocarina of Time", playtime=70),
    2: Item(name="Final Fantasy XIV Online", playtime=100000),
    3: Item(name="Super Mario Odyssey", playtime=60),
}

# Alle items ophalen
@app.get("/items")
def get_items():
    return items

# Eén item ophalen
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})

# Nieuw item toevoegen
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"message": "Item added", "item": item}

# Bestaand item aanpassen
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        return {"error": "Item not found"}

    items[item_id] = item
    return {"message": "Item updated", "item": item}

# Item verwijderen
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        return {"error": "Item not found"}

    del items[item_id]
    return {"message": "Item deleted"}