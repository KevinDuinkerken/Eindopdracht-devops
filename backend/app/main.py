
from fastapi import FastAPI

from app.database import engine, Base
from app import models

app = FastAPI(title="GameLibrary API")


# Maak tabellen aan als ze nog niet bestaan
Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "GameLibrary API is running"}
