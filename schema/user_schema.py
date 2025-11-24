from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    fullname: str = Field(..., min_length=3)
    username: str = Field(..., min_length=3)
    email: EmailStr

class UserUpdate(BaseModel):
    fullname: str | None = None
    username: str | None = None

class UserResponse(BaseModel):
    id: str
    email: str
    username: str | None
    full_name: str | None
