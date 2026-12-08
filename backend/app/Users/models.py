from pydantic import BaseModel

class User(BaseModel):
    user_id: int
    username: str
    email: str
    password_hash: str
    created_at: str