from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


#Home Route
@app.get("/")
def home():
    return {"message": "Hello World"}

#About Route
@app.get("/about")
def about():
    return {"message": "This is a  About page"}

#User Route
@app.get("/users")
def user():
    return{
        "users": ["Alice", "Bob", "Charlie"]
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    users = ["Alice", "Bob", "Charlie"]
    if 0 <= user_id < len(users):
        return {"user": users[user_id]}
    return {"error": "User not found"}

@app.get("/getbyusername")
def get_users(name:str = None):
    return {"Name": name}
