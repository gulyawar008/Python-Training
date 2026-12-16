from fastapi import FastAPI, Depends
from pydantic import BaseModel

app = FastAPI()

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class User(BaseModel):
    name: str
    age: int
    password: str
    address: Address

class UserResponse(BaseModel):
    name: str
    address: Address

@app.post("/createNewUser")
def create_user(user: User):
    return {"data": user,
            "Message": "User created successfully"
            }

@app.get("/user", response_model=UserResponse)
def get_user():
    return {
        "name": "John Doe",
        "address": {
            "street": "123 Main St",
            "city": "Anytown",
            "state": "CA",
            "zip_code": "12345"
        }
    }

# for implementing dependency injection
def common_logic():
    return {"info": "This is the User Page"}

@app.get("/profile")
def get_profile(data = Depends(common_logic)):
    return data

@app.get("/dashboard")
def get_dashboard(data = Depends(common_logic)):
    return data


