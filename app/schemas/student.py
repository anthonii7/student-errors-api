from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=255)
    major: Optional[str] = Field(default=None, max_length=100)
    gpa: Optional[float] = Field(default=None, ge=0.0, le=4.0)


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    major: Optional[str]
    gpa: Optional[float]

    model_config = ConfigDict(from_attributes=True)
