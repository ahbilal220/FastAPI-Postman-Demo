from typing import List
from uuid import uuid4, UUID
from app.models import User, UserCreate

_users: List[User] = []

def get_all_users() -> List[User]:
    return _users

def create_user(data: UserCreate) -> User:
    for user in _users:
        if user.email == data.email:
            raise ValueError("User already exists")

    user = User(id=uuid4(), **data.model_dump())
    _users.append(user)
    return user

def delete_user(user_id: UUID) -> bool:
    global _users
    for user in _users:
        if user.id == user_id:
            _users = [u for u in _users if u.id != user_id]
            return True
    return False
