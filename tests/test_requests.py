import os
import sqlite3
import tempfile
import pytest

from app import create_app

@pytest.fixture
def client():
    db_file = tempfile.NamedTemporaryFile(delete=False)
    db_path = db_file.name
    db_file.close()

    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE"] = db_path

    schema_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "migrations",
        "schema.sql"
    )

    with open(schema_path, encoding="utf-8") as schema:
        connection = sqlite3.connect(db_path)
        connection.executescript(schema.read())
        connection.close()

    with app.test_client() as client:
        yield client

    os.unlink(db_path)


def test_health_returns_online():
    app = create_app()
    app.config["TESTING"] = True

    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "online",
        "application": "Maju Flow"
    }
def test_create_request(client):
    response = client.post(
        "/requests",
        json={
            "title": "Teste de solicitação",
            "description": "Solicitação criada pelo teste",
            "requester": "Julya",
            "priority": "Alta"
        }
    )

    assert response.status_code == 201
def test_list_requests(client):
    client.post(
        "/requests",
        json={
            "title": "Solicitação para listar",
            "requester": "Julya",
            "priority": "Alta"
        }
    )

    response = client.get("/requests")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["title"] == "Solicitação para listar"
def test_update_request(client):
    created = client.post(
        "/requests",
        json={
            "title": "Solicitação para atualizar",
            "requester": "Julya",
            "priority": "Média"
        }
    )

    request_id = created.get_json()["id"]

    response = client.put(
        f"/requests/{request_id}",
        json={"status": "Concluída"}
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Solicitação atualizada com sucesso!"
def test_delete_request(client):
    created = client.post(
        "/requests",
        json={
            "title": "Solicitação para excluir",
            "requester": "Julya",
            "priority": "Baixa"
        }
    )

    request_id = created.get_json()["id"]

    response = client.delete(f"/requests/{request_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Solicitação excluída com sucesso!"
