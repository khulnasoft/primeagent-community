# utilities/ — helper scripts

Small, focused scripts for everyday PrimeAgent work. All are POSIX bash
(stdlib only) or stdlib Python — no installs needed beyond `bash`, `curl`,
`jq`, and `python3`.

| Script | Purpose |
|---|---|
| [`agent-doctor`](agent-doctor) | Verify env vars, API reachability, and auth against your PrimeAgent server |
| [`agent-logs`](agent-logs) | Tail or filter flow run events/logs via the API |
| [`agent-scaffold`](agent-scaffold) | Generate a new agent/flow project skeleton from a template |
| [`mock-primeagent`](mock-primeagent) | Local mock PrimeAgent API server — test samples without a real deployment |

## Configuration

Scripts read configuration from the environment (or a `.env` file in the
repo root / current directory):

```bash
export PRIMEAGENT_API_URL=http://localhost:8080
export PRIMEAGENT_API_KEY=...        # sent as the x-api-key header
```

See [`devenv/.env.example`](../devenv/.env.example) for the full list.

## Trying samples without a server

`mock-primeagent` implements the API endpoints used by the
`configuration/` samples (flows CRUD, run, events, agentic assist). Start
it, then point samples at it:

```bash
./utilities/mock-primeagent &                 # listens on :8080
export PRIMEAGENT_API_URL=http://localhost:8080
export PRIMEAGENT_API_KEY=anything            # mock accepts any key
cd configuration/sdk-quickstart && python3 quickstart.py demo
```

State is in-memory only — restart clears it.
