
import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    return TestClient(app)


# Test 1: Home API
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello Hareesh"}


# Test 2: Student API
def test_student(client):
    response = client.get("/student")
    assert response.status_code == 200


# Test 3: Age API
def test_age(client):
    response = client.get("/age")
    assert response.status_code == 200
    assert response.json() == {"age": 20}


# Test 4: Valid POST data
def test_create_student(client):
    response = client.post(
        "/create-student",
        json={
            "name": "Hareesh",
            "age": 21,
            "branch": "CSE-AI"
        }
    )

    assert response.status_code == 200
    assert response.json()["student"]["name"] == "Hareesh"
    assert response.json()["student"]["age"] == 21


# Test 5: Invalid POST data
def test_invalid_student_age(client):
    response = client.post(
        "/create-student",
        json={
            "name": "Hareesh",
            "age": 15,
            "branch": "CSE-AI"
        }
    )

    assert response.status_code == 422
