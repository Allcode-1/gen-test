from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class OrderCreate(BaseModel):
    title: str = Field(min_length=1, max_length=55)
    description: str | None = Field(default=None, max_length=255)


class OrderUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=55)
    description: str | None = Field(default=None, max_length=255)

    @field_validator("title")
    @classmethod
    def reject_null_title(cls, value: str | None) -> str | None:
        if value is None:
            raise ValueError("title cannot be null")
        return value


class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    created_at: datetime
    updated_at: datetime
