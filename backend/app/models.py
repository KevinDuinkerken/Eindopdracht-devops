from sqlalchemy import String, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    genre: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    rating: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )
