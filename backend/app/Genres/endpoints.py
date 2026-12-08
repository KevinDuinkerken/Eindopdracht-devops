from fastapi import APIRouter, HTTPException
from sqlmodel import select

from app.Genres.models import Genre, GenreCreate, GenreUpdate
from app.database import SessionDep


router = APIRouter(prefix="/genres", tags=["Genres"])


@router.get("", response_model=list[Genre])
def get_genres(session: SessionDep):
    genres = session.exec(select(Genre)).all()
    return genres


@router.get("/{genre_id}", response_model=Genre)
def get_genre(genre_id: int, session: SessionDep):
    genre = session.get(Genre, genre_id)

    if genre is None:
        raise HTTPException(status_code=404, detail="Genre not found")

    return genre


@router.post("", response_model=Genre, status_code=201)
def create_genre(genre: GenreCreate, session: SessionDep):
    db_genre = Genre.model_validate(genre)

    session.add(db_genre)
    session.commit()
    session.refresh(db_genre)

    return db_genre


@router.put("/{genre_id}", response_model=Genre)
def update_genre(genre_id: int, genre: GenreUpdate, session: SessionDep):
    db_genre = session.get(Genre, genre_id)

    if db_genre is None:
        raise HTTPException(status_code=404, detail="Genre not found")

    db_genre.name = genre.name

    session.commit()
    session.refresh(db_genre)

    return db_genre


@router.delete("/{genre_id}")
def delete_genre(genre_id: int, session: SessionDep):
    genre = session.get(Genre, genre_id)

    if genre is None:
        raise HTTPException(status_code=404, detail="Genre not found")

    session.delete(genre)
    session.commit()

    return {"message": "Genre deleted"}
