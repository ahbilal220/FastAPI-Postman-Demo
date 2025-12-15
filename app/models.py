from pydantic import BaseModel, EmailStr, Field
from uuid import UUID, uuid4

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr

class User(UserCreate):
    id: UUID
