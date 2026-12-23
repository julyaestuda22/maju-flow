import sqlite3
from flask import current_app


def get_db_connection():
    connection = sqlite3.connect(
        current_app.config["DATABASE"]
    )

    connection.row_factory = sqlite3.Row

    return connection
