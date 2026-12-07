import pytest
from fastapi.testclient import TestClient

import main
from api import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DATA_FILE",
str(tmp_path / "data.json"))


def test_list_empty():
    response = client.get("/expenses")

    assert response.status_code == 200
    assert response.json() == []


def test_add_expense():
    response = client.post(
        "/expenses",
        json={"amount": 250, "category":
              "кофе"},
    )

    assert response.status_code == 201
    assert response.json() == {"amount":
                               250, "category": "кофе"}


def test_added_expense_appears_in_list():
    client.post("/expenses", json=
    {"amount": 100, "category": "еда"})

    response = client.get("/expenses")

    assert response.json() == [{"amount":
                                100, "category": "еда"}]


def test_add_invalid_amount():
    response = client.post(
        "/expenses",
        json={"amount": "abc", "category":
    "еда"},
    )

    assert response.status_code == 422


def test_report():
    client.post("/expenses", json=
    {"amount": 100, "category": "еда"})
    client.post("/expenses", json=
    {"amount": 50, "category": "еда"})

    response = client.get("/report")

    assert response.json() =={"еда": 150}
