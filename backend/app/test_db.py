from unittest import result

from app.database import get_db_connection

def test_connection():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version()")

            result = cur.fetchone()

            print(result[0])

if __name__ == "__main__":
    test_connection()