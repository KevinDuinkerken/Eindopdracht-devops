from fastapi import FastAPI
from app.database import get_db_connection

app = FastAPI(title="GameLibrary API")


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
