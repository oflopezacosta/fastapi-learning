from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import text
from database import engine

app = FastAPI()


class Item(BaseModel):
    text: str
    is_done: bool = False
    user_id: int


class ItemUpdate(BaseModel):
    text: str | None = None
    is_done: bool | None = None


@app.get("/")
def root():
    return {"Hello": "World"}


# CREATE
@app.post("/items", status_code=201)
def create_item(item: Item):
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                INSERT INTO items (text, is_done, user_id)
                VALUES (:text, :is_done, :user_id)
                RETURNING id, text, is_done, user_id
            """),
            {
                "text": item.text,
                "is_done": item.is_done,
                "user_id": item.user_id
            }
        )

        return dict(result.one()._mapping)

# READ ALL
@app.get("/items")
def list_items(limit: int = 10):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT id, text, is_done, user_id
                FROM items 
                ORDER BY id
                LIMIT :limit
            """),
            {"limit": limit}
        )

        return [dict(row._mapping) for row in result]


# READ ONE
@app.get("/items/{item_id}")
def get_item(item_id: int):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT id, text, is_done, user_id
                FROM items
                WHERE id = :item_id
            """),
            {"item_id": item_id}
        )

        item = result.mappings().first()

        if item is None:
            raise HTTPException(
                status_code=404,
                detail=f"Item {item_id} not found"
            )

        return dict(item)


# UPDATE
@app.patch("/items/{item_id}")
def update_item(item_id: int, item: ItemUpdate):

    update_data = item.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields to update"
        )

    with engine.begin() as connection:

        result = connection.execute(
            text("""
                UPDATE items
                SET
                    text = COALESCE(:text, text),
                    is_done = COALESCE(:is_done, is_done)
                WHERE id = :item_id
                RETURNING id, text, is_done, user_id
            """),
            {
                "text": update_data.get("text"),
                "is_done": update_data.get("is_done"),
                "item_id": item_id
            }
        )

        updated_item = result.mappings().first()

        if updated_item is None:
            raise HTTPException(
                status_code=404,
                detail=f"Item {item_id} not found"
            )

        return dict(updated_item)


# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                DELETE FROM items
                WHERE id = :item_id
                RETURNING id, text, is_done, user_id
            """),
            {"item_id": item_id}
        )

        deleted_item = result.mappings().first()

        if deleted_item is None:
            raise HTTPException(
                status_code=404,
                detail=f"Item {item_id} not found"
            )

        return {
            "message": "Item deleted successfully",
            "deleted_item": dict(deleted_item)
        }

