from sqlmodel import SQLModel, Field


class GenreBase(SQLModel):
    name: str


class Genre(GenreBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class GenreCreate(GenreBase):
    pass


class GenreUpdate(GenreBase):
    pass
