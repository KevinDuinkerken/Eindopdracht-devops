from fastapi import APIRouter, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from app.database import SessionDep
from app.Games.models import Game, GameCreate, GameRead, GameUpdate

router = APIRouter(prefix="/games", tags=["games"])


@router.get("", response_model=list[GameRead])
def list_games(session: SessionDep):
    return session.exec(select(Game).order_by(Game.id)).all()


@router.get("/{game_id}", response_model=GameRead)
def get_game(game_id: int, session: SessionDep):
    game = session.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return game


@router.post("", response_model=GameRead, status_code=status.HTTP_201_CREATED)
def create_game(payload: GameCreate, session: SessionDep):
    game = Game.model_validate(payload)
    session.add(game)
    session.commit()
    session.refresh(game)
    return game


@router.patch("/{game_id}", response_model=GameRead)
def update_game(game_id: int, payload: GameUpdate, session: SessionDep):
    game = session.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")

    game.sqlmodel_update(payload.model_dump(exclude_unset=True))

    session.add(game)
    session.commit()
    session.refresh(game)
    return game


@router.delete("/{game_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_game(game_id: int, session: SessionDep):
    game = session.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")

    session.delete(game)
    session.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)