from fastapi import FastAPI

from .models import TodoItem as TodoItemSchema
from .schemas import TodoCreate
from .utils import get_db

app = FastAPI()
db = next(get_db())

@app.get("/")
async def read_root():
    return {"Hello": "World"}

"""
CRUD BASIC FUNCTIONS FOR TODO ITEMS
1. Create a new todo item
2. Read all todo items
3. Read a specific todo item by ID
4. Update a todo item by ID
5. Delete a todo item by ID
"""

@app.post("/todos/")
async def create_todo_item(item: TodoCreate):
    todo_item = TodoItemSchema.create_todo_item(db, title=item.title, description=item.description)
    db.close()
    return todo_item

@app.get("/todos/")
async def read_todo_items():
    todo_items = db.query(TodoItemSchema).all()

    if not todo_items:
        return {"message": "No todo items found"}
    
    db.close()
    return todo_items

@app.get("/todos/{item_id}")
async def read_todo_item(item_id: int):
    todo_item = TodoItemSchema.get_item_by_id(db, item_id=item_id)
    db.close()
    if todo_item is None:
        return {"error": "Item not found"}
    return todo_item

@app.put("/todos/{item_id}")
async def update_todo_item(item_id: int, item: TodoCreate):
    todo_item = TodoItemSchema.update_todo_item(db, item_id=item_id, title=item.title, description=item.description)
    db.close()
    if todo_item is None:
        return {"error": "Item not found"}
    return todo_item

@app.delete("/todos/{item_id}")
async def delete_todo_item(item_id: int):
    result = TodoItemSchema.delete_todo_item(db, item_id=item_id)
    db.close()
    if not result:
        return {"error": "Item not found"}
    return {"message": "Item deleted successfully"}

"""
OTHER FUNCTIONALITIES
1. Mark a todo item as completed
2. Get all completed todo items
3. Get all pending todo items
"""

@app.post("/todos/{item_id}/complete")
async def mark_todo_item_completed(item_id: int):
    todo_item = TodoItemSchema.mark_item_completed(db, item_id=item_id)
    db.close()
    if todo_item is None:
        return {"error": "Item not found"}
    return todo_item