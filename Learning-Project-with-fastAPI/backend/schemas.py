from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class BookCreate(BaseModel):
    book_id: str = Field(
        min_length=1,
        max_length=60,
        pattern=r"^[A-Za-z0-9_]+$",
        description="Letters, numbers, and underscores only",
    )
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    publisher: str = Field(min_length=1, max_length=200)
    price: float = Field(gt=0, description="Must be greater than 0")
    total_qty: int = Field(ge=1, description="At least 1 copy")

    @field_validator("book_id", "title", "author", "publisher", mode="before")
    @classmethod
    def strip_whitespace(cls, value):
        """Remove leading/trailing spaces before other checks run."""
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("book_id")
    @classmethod
    def uppercase_book_id(cls, value: str) -> str:
        """Store book IDs in a consistent uppercase form."""
        return value.upper()

    @field_validator("title", "author", "publisher")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        """After stripping, reject values that became empty."""
        if not value:
            raise ValueError("must not be blank")
        return value


class BookUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    publisher: str = Field(min_length=1, max_length=200)
    price: float = Field(gt=0, description="Must be greater than 0")
    total_qty: int = Field(ge=1, description="At least 1 copy")

    @field_validator("title", "author", "publisher", mode="before")
    @classmethod
    def strip_whitespace(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("title", "author", "publisher")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        if not value:
            raise ValueError("must not be blank")
        return value


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    book_id: str
    title: str
    author: str
    publisher: str
    price: float
    total_qty: int
    available_qty: int


class CsvUploadError(BaseModel):
    row: int
    error: str


class CsvUploadResponse(BaseModel):
    created_count: int
    error_count: int
    created: list[str]
    errors: list[CsvUploadError]
    insert_mode: str  # "loop" (<=1000 rows) or "batch" (>1000 rows)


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
