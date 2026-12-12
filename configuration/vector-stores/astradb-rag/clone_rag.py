#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Clone and configure the "Vector Store RAG" starter flow for Astra DB.

Fetches the starter flow via GET /api/v1/flows/basic_examples/, patches
the AstraDB node template (collection, token env var, database/keyspace),
and creates the flow. The server needs ASTRA_DB_APPLICATION_TOKEN and an
embedding provider key (e.g. OPENAI_API_KEY) in its environment.

Usage:
    python clone_rag.py [flow-name] [options]

Options:
    --collection NAME     Astra DB collection name (default: keep starter)
    --token-env VAR       Env var holding the Astra DB token
                          (default: ASTRA_DB_APPLICATION_TOKEN)
    --database NAME       Astra DB database name
    --keyspace NAME       Cassandra keyspace
    --api-endpoint URL    Astra DB API endpoint (empty = auto-detect)
    --dump                Print node types + AstraDB template, don't create
"""

import argparse
import json
import sys

from primeagent_client import PrimeAgentClient, PrimeAgentError

STARTER = "Vector Store RAG"


def find_nodes(data: dict, node_type: str) -> list[dict]:
    return [
        n for n in data.get("nodes", [])
        if n.get("data", {}).get("type") == node_type
    ]


def set_field(node: dict, key: str, value) -> None:
    tmpl = node.get("data", {}).get("node", {}).get("template", {})
    if key in tmpl and isinstance(tmpl[key], dict):
        tmpl[key]["value"] = value
    else:
        tmpl[key] = {"value": value, "type": "str"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="astradb-rag",
                        help="name for the created flow")
    parser.add_argument("--collection")
    parser.add_argument("--token-env", default="ASTRA_DB_APPLICATION_TOKEN")
    parser.add_argument("--database")
    parser.add_argument("--keyspace")
    parser.add_argument("--api-endpoint")
    parser.add_argument("--dump", action="store_true")
    args = parser.parse_args()

    client = PrimeAgentClient()

    print("==> fetching starter flow")
    try:
        examples = client.basic_examples()
        starter = next(
            (e for e in examples if e.get("name") == STARTER), None)
        if starter is None:
            raise PrimeAgentError(f"starter '{STARTER}' not found")
    except PrimeAgentError as e:
        print(f"    failed: {e}")
        return 1

    data = starter.get("data", {})
    astradb_nodes = find_nodes(data, "AstraDB")
    if not astradb_nodes:
        print("    no AstraDB node found in starter flow")
        return 1

    if args.dump:
        node = astradb_nodes[0]
        tmpl = node["data"]["node"].get("template", {})
        print(json.dumps({
            k: (v.get("value") if isinstance(v, dict) else v)
            for k, v in tmpl.items() if k != "code"
        }, indent=2))
        return 0

    patches = {
        "collection_name": args.collection,
        "token": args.token_env,
        "database_name": args.database,
        "keyspace": args.keyspace,
        "api_endpoint": args.api_endpoint,
    }
    for node in astradb_nodes:
        for key, value in patches.items():
            if value is not None:
                set_field(node, key, value)
        applied = [k for k, v in patches.items() if v is not None]
        print(f"    patched AstraDB node {node.get('id')}: {applied}")

    payload = {
        "name": args.name,
        "description": f"Astra DB RAG clone of '{STARTER}'",
        "access_type": "PRIVATE",
        "data": data,
    }
    flow = client.create_flow(payload)
    flow_id = flow.get("id", args.name)
    print(f"==> created flow '{args.name}' (id={flow_id})")
    print()
    print("Server environment must define:")
    print(f"  {args.token_env}   - Astra DB application token")
    print("  OPENAI_API_KEY     - or your chosen embedding/LLM provider key")
    print()
    print(f"Run it:  client.run_flow('{flow_id}', {{}})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
