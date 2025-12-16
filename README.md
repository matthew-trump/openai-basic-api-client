# OpenAI Basic API Client (FastAPI)

FastAPI service that accepts prompts via HTTP POST and forwards them to OpenAI using an environment-supplied API key. Ships with Docker support and stubs for local testing.

## Quickstart
- Python 3.11+ recommended. Create env: `python3 -m venv .venv && source .venv/bin/activate`.
- Install: `pip install -r requirements.txt` (or `-r requirements-dev.txt` for pytest).
- Configure: copy `.env.example` to `.env` and set `OPENAI_API_KEY`.
- Run local: `uvicorn app.main:app --reload --port 8000` (change `--port` if 8000 is busy).
- Smoke test: `curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"prompt":"Hello"}'`.

## Tests
- `pytest` (uses dependency overrides to avoid real OpenAI calls).

## Docker
- Build: `docker build -t openai-basic-api-client .`
- Run: `docker run --env-file .env -p 8000:8000 openai-basic-api-client`

## Deployment Notes (ECS & EKS)
- Push image to ECR: tag as `<acct>.dkr.ecr.<region>.amazonaws.com/openai-basic-api-client:latest` and `docker push`.
- ECS task: see `infra/ecs-task-def.json` for a starter task definition (Fargate, awsvpc). Use the ECR image, container port 8000, command `uvicorn app.main:app --host 0.0.0.0 --port 8000`, health check on `GET /health`, env from Secrets Manager/Parameter Store (`OPENAI_API_KEY`, optional `OPENAI_BASE_URL`, `DEFAULT_MODEL`). Attach to an ALB target group with matching health path.
- EKS: see `infra/k8s/deployment.yaml` for a starter Deployment/Service (LoadBalancer) with readiness/liveness probes on `/health`. Inject secrets via a Kubernetes Secret (`openai-secrets`) and reference as env vars.

## Project Layout
- `app/` FastAPI app (`main.py`, `config.py`, `openai_client.py`)
- `tests/` pytest suite
- `requirements*.txt` dependencies
- `Dockerfile`, `.dockerignore`, `.env.example`, `AGENTS.md`
