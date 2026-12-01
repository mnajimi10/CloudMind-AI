from unittest.mock import patch

from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


def test_chat_success():

    expected_result = {
        "answer": "You can optimize Azure costs by right-sizing VMs.",
        "sources": ["azure_cost_optimization.md"],
    }

    with patch(
        "api.routers.chat.rag_pipeline.answer",
        return_value=expected_result,
    ) as mock_answer:

        response = client.post(
            "/api/v1/chat",
            json={
                "question": "How can I reduce Azure costs?",
                "top_k": 5,
            },
        )

    assert response.status_code == 200
    assert response.json() == expected_result

    mock_answer.assert_called_once_with(
        query="How can I reduce Azure costs?",
        top_k=5,
    )


def test_chat_empty_question():

    response = client.post(
        "/api/v1/chat",
        json={
            "question": "",
            "top_k": 5,
        },
    )

    assert response.status_code == 422


def test_chat_invalid_top_k():

    response = client.post(
        "/api/v1/chat",
        json={
            "question": "How can I reduce Azure costs?",
            "top_k": 20,
        },
    )

    assert response.status_code == 422


def test_chat_llm_failure():

    with patch(
        "api.routers.chat.rag_pipeline.answer",
        side_effect=RuntimeError("Ollama unavailable"),
    ):

        response = client.post(
            "/api/v1/chat",
            json={
                "question": "How can I reduce Azure costs?",
                "top_k": 5,
            },
        )

    assert response.status_code == 503