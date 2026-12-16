from faker import Faker
from sqlmodel import Session, select
from app.database import engine, create_db_and_tables
from app.Games.models import Game

from app.Users.models import User

fake = Faker()

def seed_games(session: Session, amount: int = 50):
    if session.exec(select(Game).limit(1)).first():
        print("Games already seeded. Skipping...")
        return
    games = []
    for _ in range(amount):
        game = Game(
            title=fake.catch_phrase(),
            description=fake.text(max_nb_chars=200),
            release_date=fake.date(),
            global_rating=fake.random_int(1, 10),
            global_playtime=fake.random_int(1, 100)
        )

        games.append(game)

    session.add_all(games)

def seed_genres():
    pass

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
            seed_games(session)
            seed_users(session)

            session.commit()
            print("Database seeding completed!")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    seed_database()
