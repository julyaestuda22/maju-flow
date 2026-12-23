import sqlite3
from pathlib import Path

from config import Config


def init_db():
    database_path = Config.DATABASE
    schema_path = Path(__file__).parent.parent / "migrations" / "schema.sql"

    connection = sqlite3.connect(database_path)

    try:
        with open(schema_path, "r", encoding="utf-8") as schema_file:
            connection.executescript(schema_file.read())

        connection.commit()
        print("Banco de dados do Maju Flow criado com sucesso!")

    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
