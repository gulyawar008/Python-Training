from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routers import books, imports, issues, users
from app.core.config import settings
from app.core.database import Base, engine


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

FRIENDLY = {
    "float_parsing": "must be a number",
    "int_parsing": "must be a whole number",
    "greater_than": "must be greater than 0",
    "greater_than_equal": "must be at least 1",
    "missing": "is required",
    "string_too_short": "is too short",
    "string_too_long": "is too long",
}


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        field = err["loc"][-1] if err["loc"] else "body"
        msg = FRIENDLY.get(err["type"], err["msg"])
        errors.append({
            "field": field,
            "message": f"{field} {msg}",
        })

    return JSONResponse(
        status_code=422,
        content={
            "message": "Validation failed",
            "errors": errors,
        },
    )


app.include_router(books.router)
app.include_router(imports.router)
app.include_router(users.router)
app.include_router(issues.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Library API"}
