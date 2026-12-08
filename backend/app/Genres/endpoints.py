from fastapi import FastAPI, APIRouter
from app.Genres.models import Genre
from app.Genres.datastore import genres

router = APIRouter(prefix= "/genres")

@router.get("")
def get_genres():
    return genres

@router.get("/{genre_id}")
def get_genre(genre_id: int):
    return genres.get(genre_id, {"error": "Genre not found"})

@router.post("/{genre_id}")
def create_genre(genre_id: int, genre: Genre):
    genres[genre_id] = genre
    return {"message": "genre added", "genre": genre}

@router.put("/{genre_id}")
def update_genre(genre_id: int, genre: Genre):
    if genre_id not in genres:
        return {"error": "genre not found"}

    genres[genre_id] = genre
    return {"message": "genre updated", "genre": genre}

@router.delete("/{genre_id}")
def delete_genre(genre_id: int):
    if genre_id not in genres:
        return {"error": "genre not found"}

    del genres[genre_id]
    return {"message": "genre deleted"}