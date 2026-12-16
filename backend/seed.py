import random

from faker import Faker
from sqlmodel import Session, select

from app.Genres.models import Genre
from app.database import engine, create_db_and_tables
from app.Games.models import Game

from app.Users.models import User

fake = Faker()

GENRES = [
    "Action",
    "Adventure",
    "RPG",
    "Strategy",
    "Simulation",
    "Sports",
    "Racing",
    "Puzzle",
    "Shooter",
    "Platformer",
    "Horror",
    "Indie"
]

def seed_games(session: Session, genres: dict[str, Genre], amount: int = 50):
    if session.exec(select(Game).limit(1)).first():
        print("Games already seeded. Skipping...")
        return

    games = []

    for _ in range(amount):
        selected_genres = random.sample(
            list(genres.values()),
            k=random.randint(1, 3)
        )
        game = Game(
            title=fake.catch_phrase(),
            description=fake.text(max_nb_chars=200),
            release_date=fake.date(),
            global_rating=fake.random_int(1, 10),
            global_playtime=fake.random_int(1, 100),
            genres=selected_genres
        )

        games.append(game)

    session.add_all(games)

def seed_genres(session: Session) -> dict[str, Genre]:
    genres = {}

    for name in GENRES:
        genre = session.exec(
            select(Genre).where(Genre.name == name)
        ).first()

        if not genre:
            genre = Genre(name=name)
            session.add(genre)

        genres[name] = genre

    session.flush()

    return genres

def seed_users(session: Session, amount: int = 100) -> None:
    if session.exec(select(User).limit(1)).first():
        print("Users already seeded. Skipping...")
        return

    users = []
    for _ in range(amount):
        user = User(
            username=fake.unique.user_name(),
            password_hash="test",
            email=fake.unique.email()
        )

        users.append(user)

    session.add_all(users)

def seed_database():
    create_db_and_tables()

    with Session(engine) as session:
        try:
            genres = seed_genres(session)

            seed_games(session, genres)
            seed_users(session, amount=100)

            session.commit()
            print("Database seeding completed!")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    seed_database()
