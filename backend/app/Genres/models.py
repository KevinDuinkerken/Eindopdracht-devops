from sqlmodel import SQLModel, Field, Relationship



class GenreBase(SQLModel):
    name: str

class GameGenreRelation(SQLModel, table=True):
    __tablename__ = "games_genres"

    game_id: int | None = Field(
        default=None,
        foreign_key="games.id",
        primary_key=True
    )

    genre_id: int | None = Field(
        default=None,
        foreign_key="genres.id",
        primary_key=True
    )

class Genre(GenreBase, table=True):
    __tablename__ = "genres"

    id: int | None = Field(default=None, primary_key=True)

class GenreCreate(GenreBase):
    pass


class GenreUpdate(GenreBase):
    pass
