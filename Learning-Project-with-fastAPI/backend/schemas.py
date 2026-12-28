from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    publisher: str = Field(min_length=1, max_length=200)
    price: float = Field(gt=0, description="Must be greater than 0")
    total_qty: int = Field(ge=1, description="At least 1 copy")

    @field_validator("title", "author", "publisher", mode="before")
    @classmethod
    def strip_whitespace(cls, value):
        """Remove leading/trailing spaces before other checks run."""
        if isinstance(value, str):
            return value.strip()
        return value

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


class BookListResponse(BaseModel):
    items: list[BookResponse]
    page: int
    limit: int
    total: int
    pages: int


class CsvUploadError(BaseModel):
    row: int
    error: str


class ImportJobAccepted(BaseModel):
    job_id: str
    status: str
    message: str


class ImportJobResponse(BaseModel):
    job_id: str
    filename: str
    status: str
    created_count: int
    error_count: int
    errors: list[CsvUploadError]
    message: str | None = None


class LoginRequest(BaseModel):
    user_id: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str


class RefreshRequest(BaseModel):
    refresh_token: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    name: str
    role: str


class IssueRequest(BaseModel):
    book_id: str


class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    issue_id: str
    book_id: str
    user_id: str
    issued_date: date
