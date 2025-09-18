from typing import Union
from models.items import Item
from fastapi import APIRouter

router = APIRouter()

@router.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None, edad: int = 18):
    return {"item_id": item_id, "q": q, "edad": edad}

@router.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}