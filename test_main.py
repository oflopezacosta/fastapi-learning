
import os

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

import main

load_dotenv()

# Conexión independiente para las pruebas
TEST_DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database="fastapi_tasks_test",
)

test_engine = create_engine(TEST_DATABASE_URL)


@pytest.fixture
def client(monkeypatch):
    # Protección: verificar la base real
    with test_engine.connect() as connection:
        database_name = connection.execute(
            text("SELECT current_database()")
        ).scalar_one()

    if database_name != "fastapi_tasks_test":
        raise RuntimeError(
            "ERROR: conexión a una base de datos incorrecta"
        )

    # Sustituir el engine de la aplicación
    monkeypatch.setattr(main, "engine", test_engine)

    # Preparar datos independientes para esta prueba
    with test_engine.begin() as connection:
        connection.execute(text("DELETE FROM items"))
        connection.execute(text("DELETE FROM users"))

        user_id = connection.execute(
            text("""
                INSERT INTO users (name, email)
                VALUES ('Usuario Test', 'test@example.com')
                RETURNING id
            """)
        ).scalar_one()

        item_id = connection.execute(
            text("""
                INSERT INTO items (text, is_done, user_id)
                VALUES ('Aprender pytest', FALSE, :user_id)
                RETURNING id
            """),
            {"user_id": user_id}
        ).scalar_one()

    with TestClient(main.app) as test_client:
        test_client.test_user_id = user_id
        test_client.test_item_id = item_id
        yield test_client


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_get_items(client):
    response = client.get("/items")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_item(client):
    response = client.get(
        f"/items/{client.test_item_id}"
    )

    assert response.status_code == 200
    assert response.json()["text"] == "Aprender pytest"


def test_get_item_not_found(client):
    response = client.get("/items/999999999")

    assert response.status_code == 404


def test_create_item(client):
    response = client.post(
        "/items",
        json={
            "text": "Practicar PostgreSQL",
            "is_done": False,
            "user_id": client.test_user_id
        }
    )

    assert response.status_code == 201
    assert response.json()["text"] == "Practicar PostgreSQL"


def test_update_item(client):
    response = client.patch(
        f"/items/{client.test_item_id}",
        json={"is_done": True}
    )

    assert response.status_code == 200
    assert response.json()["is_done"] is True
    assert response.json()["text"] == "Aprender pytest"


def test_delete_item(client):
    response = client.delete(
        f"/items/{client.test_item_id}"
    )

    assert response.status_code == 200

    check = client.get(
        f"/items/{client.test_item_id}"
    )

    assert check.status_code == 404


def test_update_item_not_found(client):
    response = client.patch(
        "/items/999999999",
        json={"text": "No existe"}
    )

    assert response.status_code == 404


def test_delete_item_not_found(client):
    response = client.delete("/items/999999999")

    assert response.status_code == 404
