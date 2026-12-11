# multi-agent — orchestrating a team of flows

An example of chaining multiple PrimeAgent flows into a cooperative
"agent team" using only the public REST API.

## Concept

```
                 ┌──────────────┐
   input ──────► │  orchestrator│ ──► run researcher flow
                 │   (this app) │ ──► run writer flow
                 │              │ ──► run reviewer flow
                 └──────────────┘
                        │
                        ▼ aggregated result
```

The orchestrator is plain Python: it runs each flow via
`POST /api/v1/run/{name}`, collects results, and passes outputs forward
as `context`/`input_request` to the next stage (see the `run` endpoint
schema in PrimeAgent's OpenAPI spec).

## Files

- `team.json` — declarative team definition (flow names + order)
- `orchestrator.py` — reads `team.json`, runs stages sequentially,
  threads outputs through `context`, prints the final result
- `primeagent_client.py` — same thin client as the other samples
- `.env.example`, `requirements.txt`

## Setup & run

```bash
cp .env.example .env && set -a && source .env && set +a
pip install -r requirements.txt

# create the three flows first (see api-config/ or the PrimeAgent UI),
# then:
python orchestrator.py team.json
```

## Going further

- Parallel stages: run independent flows concurrently with
  `concurrent.futures`.
- Conditional routing: inspect each stage's output and choose the next
  flow dynamically.
- Persistence: store run IDs and poll `GET /api/v1/flows/{id}/events`
  for long-running agents (see `utilities/agent-logs`).
