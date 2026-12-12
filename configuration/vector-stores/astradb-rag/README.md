# Astra DB RAG

Clones the built-in **Vector Store RAG** starter flow and points its
Astra DB node at your collection.

## Prerequisites

- PrimeAgent server reachable (`PRIMEAGENT_API_URL`, default
  `http://localhost:7860`)
- Auth: `PRIMEAGENT_API_KEY` **or** `PRIMEAGENT_USERNAME` +
  `PRIMEAGENT_PASSWORD`
- Server-side env vars (see `.env.example`):
  `ASTRA_DB_APPLICATION_TOKEN`, `OPENAI_API_KEY` (or equivalent)

## Usage

```bash
pip install requests   # only dependency
export PRIMEAGENT_API_URL=http://localhost:7860
export PRIMEAGENT_USERNAME=primeagent PRIMEAGENT_PASSWORD=primeagent

# inspect the AstraDB node template first
python clone_rag.py --dump

# create the flow
python clone_rag.py my-rag-flow \
    --collection my_collection \
    --database my_db \
    --keyspace my_keyspace
```

The starter flow contains **two** AstraDB nodes (ingest + query); both
are patched. `--token-env` changes which environment variable name the
node reads — the token value itself never appears in the flow JSON.

## Notes

- `collection_name` left unset → the node uses `autodetect_collection`.
- Serverless Astra DB: leave `--api-endpoint` empty; dedicated clusters
  need the endpoint URL.
- The flow still needs valid LLM/embedding credentials on the server to
  actually run — the clone/create steps work without them.
