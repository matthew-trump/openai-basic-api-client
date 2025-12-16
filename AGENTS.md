# Repository Guidelines

## Project Structure & Module Organization
- `app/` contains the FastAPI service (`main.py` entrypoint, `config.py` settings, `openai_client.py` factory).
- `tests/` holds pytest suites; use dependency overrides to stub OpenAI calls.
- `.env.example` documents required configuration; copy to `.env` for local runs.
- `Dockerfile` builds the production image; `.dockerignore` trims the build context.

## Build, Test, and Development Commands
- `python3 -m venv .venv && source .venv/bin/activate` to create/enter a virtualenv (use `python3` if `python` is unavailable).
- `pip install -r requirements.txt` for runtime deps; `pip install -r requirements-dev.txt` to add pytest.
- `uvicorn app.main:app --reload --port 8000` runs the API locally; use a different port (e.g., `--port 8006`) if 8000 is taken. Hit `POST /chat` with JSON `{ "prompt": "hello" }`.
- `pytest` executes unit tests; they avoid network calls by overriding the OpenAI client dependency.
- `docker build -t openai-basic-api-client .` builds the container; `docker run --env-file .env -p 8000:8000 openai-basic-api-client` starts it.

## Coding Style & Naming Conventions
- Python 3.11+ with type hints; PEP8 style and 4-space indentation.
- Modules/files are snake_case; classes are PascalCase; variables and functions use snake_case.
- Keep endpoints small and dependency-injected (e.g., override `get_openai_client` in tests).

## Testing Guidelines
- Prefer small, isolated tests with stubbed OpenAI clients to avoid external calls.
- Assert response status, model name, and message content; include health check coverage.
- Mark any future live-call tests and guard them behind env flags to avoid surprise costs.

## Commit & Pull Request Guidelines
- Commit messages are imperative and concise (e.g., `add openai chat endpoint`).
- PRs should describe intent, include run commands (tests/lint), and call out new env vars or infra changes.
- Add sample cURL payloads or logs when altering request/response formats.

## Security & Configuration Tips
- Never commit `.env` or real keys; set `OPENAI_API_KEY` via secrets managers for ECS/EKS.
- Optional `OPENAI_BASE_URL` supports private gateways; `DEFAULT_MODEL` picks the default chat model.
- Avoid logging raw prompts or secrets; scrub headers/body before emitting debug logs.

## Deployment Notes (ECS & EKS)
- Build and push the Docker image to ECR; supply env vars via task definitions (ECS) or Secrets Manager/ConfigMap (EKS).
- Expose port 8000; add health checks hitting `/health` for container/service probes.
- Use rolling updates with small batches; enable autoscaling on CPU/memory and ensure outbound internet (or VPC endpoint) for OpenAI calls.
