from datetime import date

from pydantic import BaseModel, ConfigDict


class BookCreate(BaseModel):
    book_id: str
    title: str
    author: str
    publisher: str
    price: float
    total_qty: int


class BookUpdate(BaseModel):
    title: str
    author: str
    publisher: str
    price: float
    total_qty: int


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    book_id: str
    title: str
    author: str
    publisher: str
    price: float
    total_qty: int
    available_qty: int


class LoginRequest(BaseModel):
    user_id: str
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    name: str
    role: str


class IssueRequest(BaseModel):
    book_id: str
    user_id: str


class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    issue_id: str
    book_id: str
    user_id: str
    issued_date: date
