# sdk-quickstart — minimal PrimeAgent API client + first run

The smallest possible example: a ~100-line Python client for the
PrimeAgent REST API and a script that creates a flow and runs it.

## Prerequisites

- A running PrimeAgent server (see [`../../devenv/`](../../devenv/))
- Python 3.10+
- `pip install -r requirements.txt`

## Setup

```bash
cp .env.example .env
# edit .env: PRIMEAGENT_API_URL + auth (API key OR username/password)
set -a && source .env && set +a
```

## Run

```bash
python quickstart.py "my-first-flow"
```

This will:

1. `POST /api/v1/flows/` — create a flow named `my-first-flow`
2. `POST /api/v1/run/my-first-flow` — execute it
3. Print the run response

## Files

- `primeagent_client.py` — thin, reusable client (auth, GET/POST helpers)
- `quickstart.py` — the end-to-end example
- `requirements.txt` — pinned dependencies
