from app.database import get_db_connection


def create_request(title, description, requester, priority="Média"):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO requests (title, description, requester, priority)
            VALUES (?, ?, ?, ?)
            """,
            (title, description, requester, priority)
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_all_requests():
    connection = get_db_connection()

    try:
        requests = connection.execute(
            "SELECT * FROM requests ORDER BY created_at DESC"
        ).fetchall()

        return requests

    finally:
        connection.close()


def update_request(request_id, status=None, priority=None, responsible=None):
    connection = get_db_connection()

    try:
        connection.execute(
            """
            UPDATE requests
            SET
                status = COALESCE(?, status),
                priority = COALESCE(?, priority),
                responsible = COALESCE(?, responsible),
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (status, priority, responsible, request_id)
        )

        connection.commit()

        return connection.total_changes > 0

    finally:
        connection.close()

def delete_request(request_id):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM requests WHERE id = ?",
            (request_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()

