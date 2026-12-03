from pydantic import BaseModel

class Game(BaseModel):
    title: str
    description: str
    release_date: str
    global_rating: float
    global_playtime: int
