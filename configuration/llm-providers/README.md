# llm-providers — wiring model providers into PrimeAgent flows

How to point a PrimeAgent flow at different LLM providers
(OpenAI, Anthropic, Google) when configuring agents programmatically.

## Provider keys

Add the keys your flows need to `.env` (see `.env.example`):

```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
```

PrimeAgent resolves provider credentials server-side — these env vars are
needed by the **samples** that call provider APIs directly (e.g. to
pre-validate a key or run a provider-side check), and by self-hosted
PrimeAgent deployments configured via environment.

## Flow payloads

Each provider has a JSON template under `payloads/` showing how provider
and model selection is expressed inside a flow's `data` field. Treat these
as **templates**: the exact `data` schema evolves with PrimeAgent versions —
cross-check against
[`docs/openapi/openapi.json`](https://github.com/khulnasoft/PrimeAgent/blob/main/docs/openapi/openapi.json)
and the Flow builder UI.

| Provider | Template | Notes |
|---|---|---|
| OpenAI | `payloads/openai.json` | GPT-4o / o-series models |
| Anthropic | `payloads/anthropic.json` | Claude models |
| Google | `payloads/google.json` | Gemini models |

## Validating a provider key

```bash
python check_provider.py openai      # or anthropic / google
```

`check_provider.py` makes a minimal authenticated request to each
provider's API using only stdlib `urllib` — useful in CI to verify keys
before deploying flows.
