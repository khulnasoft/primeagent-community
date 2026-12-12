# Deployment configurations

Options for running a PrimeAgent server that the samples in this repo
(and the PrimeAgent UI) can talk to.

## Option 1 — local backend (development)

```bash
git clone https://github.com/khulnasoft/PrimeAgent
cd PrimeAgent
uv sync --extra postgresql
uv run uvicorn --factory primeagent.main:create_app \
    --host 0.0.0.0 --port 7860 --env-file .env
```

Default superuser: `primeagent` / `primeagent` (override with
`PRIMEAGENT_SUPERUSER` / `PRIMEAGENT_SUPERUSER_PASSWORD`).

## Option 2 — Docker Compose (API only)

[`docker-compose.api.yml`](docker-compose.api.yml) runs just the
backend container with SQLite — enough for the API samples in this repo.
For the full production stack (Traefik proxy, frontend, Postgres, Redis,
RabbitMQ, Prometheus/Grafana) use the upstream compose:

```bash
git clone https://github.com/khulnasoft/PrimeAgent
cd PrimeAgent/deploy && cp .env.example .env   # then edit .env
docker compose up -d
```

## Option 3 — Kubernetes / Helm

Upstream charts live in [`PrimeAgent/helm/`](https://github.com/khulnasoft/PrimeAgent/tree/main/helm):

- `primeagent-runtime` — headless agent runtime workers
- `primeagent-ide` — full IDE deployment (backend + frontend)

## Backend environment variables

All backend settings are prefixed `PRIMEAGENT_`. The ones that matter
for API clients:

| Variable | Purpose | Default |
| --- | --- | --- |
| `PRIMEAGENT_DATABASE_URL` | DB URL (`sqlite:///./primeagent.db` or `postgresql://...`) | sqlite |
| `PRIMEAGENT_PORT` | API port | `7860` |
| `PRIMEAGENT_HOST` | Bind address | `0.0.0.0` |
| `PRIMEAGENT_AUTO_LOGIN` | Skip login UI flow (API keys still required for some endpoints) | off |
| `PRIMEAGENT_SUPERUSER` / `PRIMEAGENT_SUPERUSER_PASSWORD` | Bootstrap admin credentials | `primeagent` / `primeagent` |
| `PRIMEAGENT_CONFIG_DIR` | Where flows/users are stored | built-in dir |
| `PRIMEAGENT_STORE_ENVIRONMENT_VARIABLES` | Persist env vars entered in the UI | off |
| `PRIMEAGENT_REMOVE_API_KEYS` | Strip API keys from stored flows | off |
| `PRIMEAGENT_LANGCHAIN_CACHE` | Cache backend (`SQLiteCache`, Redis, ...) | `SQLiteCache` |

LLM provider keys (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`,
`GOOGLE_API_KEY`, vector-store tokens, ...) are read from the server
process environment — see each `configuration/` sample's `.env.example`.

## Client-side env vars

Every sample in this repo reads:

| Variable | Purpose |
| --- | --- |
| `PRIMEAGENT_API_URL` | Base URL, default `http://localhost:7860` |
| `PRIMEAGENT_API_KEY` | API key (`x-api-key` header) |
| `PRIMEAGENT_USERNAME` / `PRIMEAGENT_PASSWORD` | Login fallback; an API key is auto-provisioned when the server requires one |
