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

Provider wiring lives inside a `LanguageModelComponent` node's
`data.node.template` in a flow's `data` graph. Each file under
`payloads/` contains the **real template fields** extracted from a live
PrimeAgent server:

| File | Provider value | Default model | Env var referenced by `api_key` |
|---|---|---|---|
| `payloads/openai.json` | `OpenAI` | `gpt-4o-mini` | `OPENAI_API_KEY` |
| `payloads/anthropic.json` | `Anthropic` | `claude-sonnet-4-5-20250929` | `ANTHROPIC_API_KEY` |
| `payloads/google.json` | `Google` | `gemini-2.5-flash` | `GOOGLE_API_KEY` |

Key facts (verified against PrimeAgent v1.10):

- `provider` must be exactly `OpenAI`, `Anthropic`, or `Google`.
- `model_name.value` must be one of the provider's `options` list —
  each payload includes the current option list.
- `api_key.value` is **not** the secret itself — it's the *name* of an
  environment variable (or stored credential) resolved server-side
  (`load_from_db: true`). Set the real key as an env var on the
  PrimeAgent server, e.g. `OPENAI_API_KEY=sk-...`.

To use a payload: merge its `template` object into the
`LanguageModelComponent` node's `data.node.template` in your flow JSON
(see `api-config/flows/example-flow.json` for a complete graph).

## Validating a provider key

```bash
python check_provider.py openai      # or anthropic / google
```

`check_provider.py` makes a minimal authenticated request to each
provider's API using only stdlib `urllib` — useful in CI to verify keys
before deploying flows.
