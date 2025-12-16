from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel

from .config import settings
from .openai_client import get_openai_client


class ChatRequest(BaseModel):
    prompt: str
    model: str | None = None
    max_tokens: int | None = None
    temperature: float | None = None


class ChatResponse(BaseModel):
    model: str
    message: str


app = FastAPI(title="OpenAI Basic API Client", version="0.1.0")


@app.post("/chat", response_model=ChatResponse)
async def create_chat(
    request: ChatRequest, client=Depends(get_openai_client)
) -> ChatResponse:
    """Accept a prompt, forward it to OpenAI, and return the first message."""

    try:
        completion = client.chat.completions.create(
            model=request.model or settings.default_model,
            messages=[{"role": "user", "content": request.prompt}],
            max_tokens=request.max_tokens,
            temperature=request.temperature,
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    message = completion.choices[0].message
    content = message.content or ""
    return ChatResponse(model=completion.model, message=content)


@app.get("/health")
async def health() -> dict[str, str]:
    """Simple health check endpoint."""

    return {"status": "ok"}
