# configuration/ — programmatic agent configuration samples

Self-contained examples showing how to configure PrimeAgent agents and
workflows **programmatically** through the REST API
(`/api/v1/...`, `x-api-key` auth — see
[`docs/openapi/openapi.json`](https://github.com/khulnasoft/PrimeAgent/blob/main/docs/openapi/openapi.json)
in the PrimeAgent repo).

| Sample | What it shows |
|---|---|
| [`sdk-quickstart/`](sdk-quickstart/) | Minimal thin SDK + first agent run end-to-end |
| [`api-config/`](api-config/) | Flow CRUD: create, read, update, delete, run flows via the API |
| [`llm-providers/`](llm-providers/) | Provider/model wiring for OpenAI, Anthropic, Google |
| [`multi-agent/`](multi-agent/) | Orchestrating multiple flows as a team |
| [`vector-stores/`](vector-stores/) | RAG setups for built-in vector-store components (Astra DB, Chroma, PGVector, Pinecone, ...) |
| [`deployment/`](deployment/) | Running a PrimeAgent server: local, Docker Compose, Helm |

## Which sample do I need?

- **Just want to run an agent from code** → `sdk-quickstart`
- **Managing flows as code (GitOps-style)** → `api-config`
- **Choosing/configuring an LLM provider** → `llm-providers`
- **Chaining several agents together** → `multi-agent`
- **RAG / document retrieval** → `vector-stores`
- **Standing up a server to point the samples at** → `deployment`

## Common setup

Every sample needs:

```bash
cp .env.example .env   # then edit
source .env            # or: export $(grep -v '^#' .env | xargs)
pip install -r requirements.txt   # if present
```

Required variables (see each sample's `.env.example`):

- `PRIMEAGENT_API_URL` — your PrimeAgent server (default `http://localhost:7860`)
- Auth — **one of**:
  - `PRIMEAGENT_API_KEY` — API key sent as the `x-api-key` header, or
  - `PRIMEAGENT_USERNAME` + `PRIMEAGENT_PASSWORD` — the client logs in via
    `POST /api/v1/login` and uses the Bearer token (works with
    `PRIMEAGENT_AUTO_LOGIN` deployments out of the box)
