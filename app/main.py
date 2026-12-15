from fastapi import FastAPI

from app.database import Base, engine
from app.exceptions import (
    AppValidationError,
    DuplicateError,
    NotFoundError,
    app_validation_handler,
    duplicate_handler,
    not_found_handler,
)
from app.models import student  # imported so Base knows about the Student table
from app.routers import students

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student API with Custom Errors")

# hook each custom exception up to its handler
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(DuplicateError, duplicate_handler)
app.add_exception_handler(AppValidationError, app_validation_handler)

app.include_router(students.router)


@app.get("/")
def root():
    return {"app": "Student API with Custom Errors", "docs": "/docs"}
