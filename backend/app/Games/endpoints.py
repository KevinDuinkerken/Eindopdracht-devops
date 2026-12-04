from fastapi import FastAPI, APIRouter
from Games.models import Game
from Games.datastore import games

router = APIRouter(prefix= "/games")

@router.get("")
def get_games():
    return games

@router.get("/{game_id}")
def get_game(game_id: int):
    return games.get(game_id, {"error": "Game not found"})

@router.post("/{game_id}")
def create_game(game_id: int, game: Game):
    games[game_id] = game
    return {"message": "game added", "game": game}

@router.put("/{game_id}")
def update_game(game_id: int, game: Game):
    if game_id not in games:
        return {"error": "game not found"}

    games[game_id] = game
    return {"message": "game updated", "game": game}

@router.delete("/{game_id}")
def delete_game(game_id: int):
    if game_id not in games:
        return {"error": "game not found"}

    del games[game_id]
    return {"message": "game deleted"}