# utilities/ — helper scripts

Small, focused scripts for everyday PrimeAgent work. All are POSIX bash
(stdlib only) or stdlib Python — no installs needed beyond `bash`, `curl`,
`jq`, and `python3`.

| Script | Purpose |
|---|---|
| [`agent-doctor`](agent-doctor) | Verify env vars, API reachability, and auth against your PrimeAgent server |
| [`agent-logs`](agent-logs) | Tail or filter flow run events/logs via the API |
| [`agent-scaffold`](agent-scaffold) | Generate a new agent/flow project skeleton from a template |

## Configuration

Scripts read configuration from the environment (or a `.env` file in the
repo root / current directory):

```bash
export PRIMEAGENT_API_URL=http://localhost:8080
export PRIMEAGENT_API_KEY=...        # sent as the x-api-key header
```

See [`devenv/.env.example`](../devenv/.env.example) for the full list.
