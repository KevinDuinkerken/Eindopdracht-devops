from fastapi import FastAPI
from app.database import get_db_connection
from app.Games.endpoints import router as games_router
from app.Genres.endpoints import router as genres_router
from app.Users.endpoints import router as users_router
app = FastAPI(title="GameLibrary API")

app.include_router(games_router)
app.include_router(genres_router)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "GameLibrary API is running"}

@app.get("/games")
def get_games():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM games")

            games = cur.fetchall()

            return games
