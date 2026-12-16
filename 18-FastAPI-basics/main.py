from fastapi import FastAPI
from pydantic import BaseModel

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

@app.get("/users/index/{user_index}")
def get_user_by_index(user_index: int):
    return {"user_index": user_index}

@app.get("/getByUserName")
def get_users(name:str = None):
    return {"Name": name}

#optional query parameters
@app.get("/products")
def get_users(limit:int = 20):
    return {"Limit": limit}

#multiple query parameters and setting default values
@app.get("/items")
def get_users(name: str = None, price: int = 0):
    return {"Name": name, 
            "Price": price}


#post request

@app.post("/createUser")
class User(BaseModel):
    name: str
    age: int

def create_user(user: User):
    return {"data": user,
            "Message": "User created successfully"
            }