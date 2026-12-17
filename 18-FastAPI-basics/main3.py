from fastapi import FastAPI, HTTPException, Request
from models import Todo, TodoResponse

app = FastAPI(title="Todo API")

todos = []


@app.get("/")
def home():
    return {"message": "Welcome to Todo API"}


@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: Todo):

    todo_data = {
        "id": len(todos) + 1,
        **todo.model_dump()
    }

    todos.append(todo_data)

    return todo_data

@app.get("/todos", response_model=list[TodoResponse])
def get_all_todos():
    return todos


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):

    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, updated_todo: Todo):

    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos[index] = {
                "id": todo_id,
                **updated_todo.model_dump()
            }

            return todos[index]

    raise HTTPException(status_code=404, detail="Todo not found")


@app.patch("/todos/{todo_id}", response_model=TodoResponse)
def patch_todo(todo_id: int, updated_data: dict):

    for todo in todos:

        if todo["id"] == todo_id:
            todo.update(updated_data)
            return todo

    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(index)
            return {
                "message": "Todo deleted successfully"
            }

    raise HTTPException(status_code=404, detail="Todo not found")


@app.middleware("http")
async def my_middleware(request: Request, call_next):
    print("Request Received")
    response = await call_next(request)
    print("Response Next")

    return response