import pytest

from app import app, find_answer, preprocess


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_preprocessing_removes_stop_words():
    assert preprocess("How can I complete the tasks?") == "complete tasks"


def test_matching_finds_certificate_answer():
    faq, score = find_answer("Will I receive a certificate?")
    assert faq["question"] == "Will I receive a certificate?"
    assert score > 0.18


def test_chat_endpoint_returns_answer(client):
    response = client.post("/api/chat", json={"message": "How many tasks do I need to complete?"})
    assert response.status_code == 200
    data = response.get_json()
    assert data["fallback"] is False
    assert "two or three" in data["answer"].lower()


def test_empty_message_is_rejected(client):
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 400


def test_faq_endpoint(client):
    response = client.get("/api/faqs")
    assert response.status_code == 200
    assert len(response.get_json()) >= 10
