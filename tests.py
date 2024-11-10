import pytest
from fastapi.testclient import TestClient
from main import app  
from get_db import get_db  # Définir `get_db` pour injecter une session de test
from sqlalchemy.orm import Session
from auth import create_access_token  # Pour générer des tokens d'accès
from database_test import engine
import models

models.Base.metadata.create_all(bind=engine)

database = r"tests_bd.db"
client = TestClient(app)

def test_create_user():
    user_data = {"username": "userTest", "password": "password"}
    response = client.post("/register/", json=user_data)
    assert response.status_code == 200
    assert response.json()["username"] == "userTest"

@pytest.fixture
def auth_headers():
    token = create_access_token(data={"sub": "userTest"})
    headers = {"Authorization": f"Bearer {token}"}
    return headers

@pytest.fixture
def gamemodel_fixture(auth_headers):
    response = client.get("/new_model", headers=auth_headers)
    assert response.status_code == 200  
    return response.json()

def test_login_for_access_token():
    response = client.post("/token", data={"username": "userTest", "password": "password"})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_read_users_me(auth_headers):
    response = client.get("/users/me", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["username"] == "userTest"

def test_create_gamemodel(auth_headers):
    response = client.get("/new_model", headers=auth_headers)
    assert response.status_code == 200
    assert "id_gamemodel" in response.json()

def test_get_card(gamemodel_fixture):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    gamemodel_cards = gamemodel_fixture["cards"]
    print(gamemodel_id)
    response = client.get(f"/card/{gamemodel_id}/{gamemodel_cards[0]["word"]}")
    assert response.status_code == 200
    assert "word" in response.json()

@pytest.fixture
def test_create_association(gamemodel_fixture):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    gamemodel_card = gamemodel_fixture["cards"]
    association = {
        'id_gamemodel': gamemodel_id,
        'key_word': "test"
    }
    association_data = {"association": association, "cards": [gamemodel_card[0]]}
    response = client.post("/association", json=association_data)
    assert response.status_code == 200
    assert "id_association" in response.json()
    return response.json()

def test_delete_association(test_create_association):
    response = client.delete(f"/association?id_association={test_create_association["id_association"]}")
    assert response.status_code == 200

def test_get_game_model_associations(gamemodel_fixture):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    response = client.get(f"/{gamemodel_id}/associations")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_game_model_associations_resume(gamemodel_fixture):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    response = client.get(f"/{gamemodel_id}/resume_associations")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_finished_game_model(gamemodel_fixture):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    response = client.put(f"/finished_gamemodel?id_gamemodel={gamemodel_id}&title=FinishedGame")
    assert response.status_code == 200

def test_delete_gamemodel(gamemodel_fixture,auth_headers):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    response = client.delete(f"/gamemodel?id_gamemodel={gamemodel_id}", headers=auth_headers)
    assert response.status_code == 200

@pytest.fixture
def test_create_played_game(gamemodel_fixture, auth_headers):
    gamemodel_id = gamemodel_fixture["id_gamemodel"]
    response = client.post(
        f"/game?id_gamemodel={gamemodel_id}&rounds={5}&won=true",
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id_gamemodel"] == gamemodel_id
    assert data["nb_rounds"] == 5
    assert data["won"] is True
    assert data["username"] == "userTest"
    return response.json()

def test_get_statistics(auth_headers):
    response = client.get("/statistics", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "nbGames" in data
    assert "score" in data
    assert "percentageSuccess" in data
    assert "avgNbRounds" in data

def test_get_games():
    response = client.get("/games")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_user(auth_headers):
    user_before_delete = client.get("/users/me", headers=auth_headers)
    assert user_before_delete is not None

    response = client.delete("/user/me", headers=auth_headers)
    assert response.status_code == 200

    user_after_delete = client.get("/users/me", headers=auth_headers)
    assert user_after_delete.status_code == 401