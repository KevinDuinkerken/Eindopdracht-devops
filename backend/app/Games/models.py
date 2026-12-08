from pydantic import model_validator
from sqlmodel import Field, SQLModel


class GameBase(SQLModel):
    title: str = Field(min_length=2)
    description: str = Field(min_length=2)
    release_date: str
    global_rating: float = Field(ge=0, le=10)
    global_playtime: int = Field(ge=0)


class Game(GameBase, table=True):
    __tablename__ = "games"

    id: int | None = Field(default=None, primary_key=True)


class GameCreate(GameBase):
    pass


class GameRead(GameBase):
    id: int


class GameUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=2)
    description: str | None = Field(default=None, min_length=2)
    release_date: str | None = None
    global_rating: float | None = Field(default=None, ge=0, le=10)
    global_playtime: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def reject_explicit_nulls(self):
        for field in self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self