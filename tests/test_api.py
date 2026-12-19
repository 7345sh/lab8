from fastapi.testclient import TestClient

from lab8.api import app


# Создание клиента для тестирования API
client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Average Calculator API"
    }


def test_calculate_average():
    response = client.post(
        "/average",
        json={"numbers": [2, 4, 6, 8]}
    )

    assert response.status_code == 200
    assert response.json() == {"average": 5.0}


def test_empty_numbers():
    response = client.post(
        "/average",
        json={"numbers": []}
    )

    assert response.status_code == 400
