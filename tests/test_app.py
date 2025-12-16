from fastapi.testclient import TestClient

from app.main import app
from app.openai_client import get_openai_client


class _FakeMessage:
    def __init__(self, content: str) -> None:
        self.content = content


class _FakeChoice:
    def __init__(self, content: str) -> None:
        self.message = _FakeMessage(content)


class _FakeCompletion:
    def __init__(self, model: str, content: str) -> None:
        self.model = model
        self.choices = [_FakeChoice(content)]


class _FakeChatCompletions:
    def create(self, model: str, **_: object) -> _FakeCompletion:  # noqa: ANN003
        return _FakeCompletion(model=model, content="hello back")


class _FakeChat:
    def __init__(self) -> None:
        self.completions = _FakeChatCompletions()


class _FakeClient:
    def __init__(self) -> None:
        self.chat = _FakeChat()


client = TestClient(app)


def teardown_function() -> None:  # type: ignore[override]
    app.dependency_overrides.clear()


def test_chat_returns_completion() -> None:
    app.dependency_overrides[get_openai_client] = lambda: _FakeClient()

    response = client.post("/chat", json={"prompt": "hello"})
    assert response.status_code == 200

    body = response.json()
    assert body["message"] == "hello back"
    assert body["model"]


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
