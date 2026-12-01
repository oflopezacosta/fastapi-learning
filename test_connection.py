
from sqlalchemy import text
from database import engine


def main():
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT id, text, is_done, user_id FROM items")
        )

        print("Conexión exitosa con PostgreSQL")

        for item in result:
            print(item)


if __name__ == "__main__":
    main()
