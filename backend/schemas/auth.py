from datetime import date, datetime
import re
from pydantic import BaseModel, Field, field_validator


EMAIL_REGEX = re.compile(r"^\S+@\S+\.\S+$")


def _validate_email(value: str) -> str:
    cleaned = value.strip().lower()
    if not EMAIL_REGEX.match(cleaned):
        raise ValueError("Enter a valid email address.")
    return cleaned


class SignupRequest(BaseModel):
    email: str
    password: str = Field(min_length=6, max_length=128)
    full_name: str = Field(min_length=1, max_length=150)

    @field_validator("email")
    @classmethod
    def check_email(cls, v: str) -> str:
        return _validate_email(v)

    @field_validator("full_name")
    @classmethod
    def check_name(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Full name is required.")
        return cleaned


class LoginRequest(BaseModel):
    email: str
    password: str = Field(min_length=1, max_length=128)

    @field_validator("email")
    @classmethod
    def check_email(cls, v: str) -> str:
        return _validate_email(v)


class UserProfileUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=150)
    email: str | None = None
    phone: str | None = Field(default=None, max_length=40)
    dob: date | None = None
    qualification: str | None = Field(default=None, max_length=200)
    experience_summary: str | None = Field(default=None, max_length=200)
    career_objective: str | None = None
    photo_url: str | None = Field(default=None, max_length=500)

    @field_validator("email")
    @classmethod
    def check_email(cls, v: str | None) -> str | None:
        if v is None:
            return None
        return _validate_email(v)

    @field_validator("full_name")
    @classmethod
    def check_name(cls, v: str | None) -> str | None:
        if v is None:
            return None
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Full name cannot be empty.")
        return cleaned


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    phone: str | None = None
    dob: date | None = None
    qualification: str | None = None
    experience_summary: str | None = None
    career_objective: str | None = None
    photo_url: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
