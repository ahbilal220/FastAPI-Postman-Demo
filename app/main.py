from fastapi import FastAPI, HTTPException, status
from uuid import UUID
from app.models import User, UserCreate
from app import storage

app = FastAPI(
    title="Postman Demo API",
    version="2.0.0",
    description="Demonstrates API testing concepts using FastAPI + Postman"
)

@app.get("/health")
def health_check():
    return {
        "message": "API Working",
        "status": "OK"
    }

@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    try:
        return storage.create_user(user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/users", response_model=list[User])
def get_users():
    return storage.get_all_users()

@app.delete("/users/{user_id}")
def delete_user(user_id: UUID):
    deleted = storage.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "message": "User Deleted"
    }
