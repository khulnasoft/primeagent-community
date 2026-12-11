# devenv/ — development environment recipes

Get a fully working PrimeAgent development environment in one step.

## Option 1: Dev Container (recommended)

Works in VS Code, GitHub Codespaces, JetBrains, and any
[Dev Containers](https://containers.dev/) compatible tool.

1. Clone this repo.
2. Open it in your IDE and choose **Reopen in Container**
   (VS Code: `Dev Containers: Reopen in Container`).
3. `devenv/setup.sh` runs automatically: verifies Python 3.12, Node 22,
   `uv`, makes utilities executable, and runs `agent-doctor`.

The image provides:

- Python 3.12 (PrimeAgent requires `>=3.10,<3.14`)
- Node.js 22 LTS + npm
- `uv`/`uvx` (Astral)
- `git`, `curl`, `jq`, `make`, `shellcheck`
- Docker-in-Docker for running PrimeAgent locally

## Option 2: Docker / docker-compose

```bash
cd devenv
cp .env.example .env   # fill in PRIMEAGENT_API_URL / keys
docker compose up -d   # or: docker compose run --rm dev
```

The compose file mounts the repo at `/workspace` and forwards port 8080
for a locally running PrimeAgent server.

## Option 3: Plain Dockerfile

```bash
docker build -f devenv/Dockerfile -t primeagent-dev .
docker run -it -v "$PWD:/workspace" primeagent-dev
```

## Next steps

- Run `./utilities/agent-doctor` to verify connectivity.
- Try a sample in [`configuration/`](../configuration/).
