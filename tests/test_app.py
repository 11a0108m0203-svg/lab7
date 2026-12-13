from unittest.mock import MagicMock

import app as app_module


def test_health():
    client = app_module.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_version():
    client = app_module.app.test_client()
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json["version"] == "9.9.9"


def test_add_note(monkeypatch):
    fake_conn = MagicMock()
    fake_cursor = MagicMock()

    fake_conn.__enter__.return_value = fake_conn
    fake_cursor.__enter__.return_value = fake_cursor
    fake_conn.cursor.return_value = fake_cursor
    fake_cursor.fetchone.return_value = (123,)

    monkeypatch.setattr(
        app_module,
        "get_conn",
        lambda: fake_conn
    )

    client = app_module.app.test_client()
    response = client.post(
        "/notes",
        json={"title": "Тестовая заметка", "body": "Тест"}
    )

    assert response.status_code == 201
    assert response.json["id"] == 123
    fake_cursor.execute.assert_called_once()
