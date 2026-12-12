# Vector store configurations

PrimeAgent ships vector-store components for retrieval-augmented
generation (RAG) flows. This directory contains community-maintained
setups for wiring them up.

## Available store components

The following vector-store components are built into PrimeAgent
(`wfx` component framework). Pick the node type matching your backend:

| Component node type | Backing service |
| --- | --- |
| `AstraDB` | DataStax Astra DB |
| `Chroma` | Chroma |
| `FAISS` / `local_db` | Local in-process vector index |
| `Milvus` | Milvus / Zilliz |
| `MongoDBAtlas` | MongoDB Atlas Vector Search |
| `OpenSearch` | OpenSearch k-NN |
| `PGVector` | PostgreSQL + pgvector |
| `Pinecone` | Pinecone |
| `Qdrant` | Qdrant |
| `Supabase` | Supabase pgvector |
| `Upstash` | Upstash Vector |
| `Vectara` / `VectaraRAG` | Vectara |
| `Cassandra` / `CassandraGraph` | Apache Cassandra (+ vector) |
| `ClickHouse` | ClickHouse |
| `Couchbase` | Couchbase Capella |
| `Elasticsearch` | Elasticsearch k-NN |
| `HCD` | HCD (Huawei) vector store |

Component names above are the `type` values used in flow `data.nodes`.
Each store node exposes store-specific fields in
`data.node.template` — credentials are referenced by **environment
variable name**, not by value.

## Samples

- [`astradb-rag/`](astradb-rag/) — clones the "Vector Store RAG"
  starter flow and configures the Astra DB node for your collection.

## Adding a sample

To contribute a setup for another store, copy `astradb-rag/` and adjust:

1. Fetch the starter flow (`Vector Store RAG`, `Hybrid Search RAG`,
   `Knowledge Ingestion`, or `Knowledge Retrieval`) via
   `GET /api/v1/flows/basic_examples/`.
2. Patch the vector-store node's `template` fields (see the live
   template for exact keys — run `clone_rag.py --dump` to inspect).
3. Document required env vars in `.env.example`.

To discover a node's full template, create the flow in the PrimeAgent
UI once, then `GET /api/v1/flows/{id}` and inspect
`data.nodes[].data.node.template`.
