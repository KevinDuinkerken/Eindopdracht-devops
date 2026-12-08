from fastapi import FastAPI, APIRouter
from app.Users.models import User
from app.Users.datastore import users

router = APIRouter(prefix= "/users")

@router.get("")
def get_users():
    return users

@router.get("/{user_id}")
def get_user(user_id: int):
    return users.get(user_id, {"error": "User not found"})

@router.post("/{user_id}")
def create_user(user_id: int, user: User):
    users[user_id] = user
    return {"message": "user added", "user": user}

@router.put("/{user_id}")
def update_user(user_id: int, user: User):
    if user_id not in users:
        return {"error": "User not found"}

    users[user_id] = user
    return {"message": "User updated", "user": user}

@router.delete("/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        return {"error": "Users not found"}

    del users[user_id]
    return {"message": "user deleted"}