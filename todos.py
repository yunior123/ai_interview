from fastapi import FastAPI

app = FastAPI()

todos = []

@app.get("/")
def home():
    return {"message": "Todo API"}

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def add(todo: dict):
    todos.append(todo)
    return todo