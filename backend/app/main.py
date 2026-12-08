
from app.Games.endpoints import router as games_router
from app.Genres.endpoints import router as genres_router
from app.Users.endpoints import router as users_router
from app.database import create_db_and_tables

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="GameLibrary API", lifespan=lifespan)

app.include_router(games_router)
app.include_router(genres_router)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "GameLibrary API is running"}

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    # The request-scoped session closes and rolls back an unfinished transaction.
    return JSONResponse(status_code=409, content={"detail": "Database integrity conflict"})


@app.get("/", tags=["health"])
def health_check():
    return {"status": "ok"}
