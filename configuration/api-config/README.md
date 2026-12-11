# api-config — flow CRUD as code

Manage PrimeAgent flows entirely through the REST API — the GitOps-style
approach: flows defined as JSON in your repo, synced by script.

## What it demonstrates

- `GET /api/v1/flows/` — list flows
- `POST /api/v1/flows/` — create from `flows/<name>.json`
- `PATCH /api/v1/flows/{id}` — update
- `DELETE /api/v1/flows/{id}` — delete
- `POST /api/v1/run/{name}` — trigger a run
- `GET /api/v1/flows/{id}/events` — poll run events

## Layout

```
api-config/
├── primeagent_client.py     # same thin client as sdk-quickstart
├── manage_flows.py          # CLI: list/create/update/delete/run/sync
├── flows/                   # your flow definitions as JSON
│   └── example-flow.json
├── .env.example
└── requirements.txt
```

## Usage

```bash
cp .env.example .env && set -a && source .env && set +a
pip install -r requirements.txt

python manage_flows.py list
python manage_flows.py create flows/example-flow.json
python manage_flows.py run example-flow
python manage_flows.py sync    # create-or-update every flows/*.json
```

`flows/*.json` files follow the `FlowCreate` schema — see
`docs/openapi/openapi.json` in PrimeAgent for all fields (`name` is the
only required one).
