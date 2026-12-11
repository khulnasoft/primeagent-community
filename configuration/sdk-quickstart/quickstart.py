#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""End-to-end quickstart: clone a starter flow, run it.

Usage: python quickstart.py [flow-name]

Creates a runnable flow by cloning the "Basic Prompting" starter example
(via GET /api/v1/flows/basic_examples/), then executes it. Running needs
LLM provider credentials configured on the PrimeAgent server.
"""

import json
import sys

from primeagent_client import PrimeAgentClient, PrimeAgentError

STARTER = "Basic Prompting"


def main() -> int:
    name = sys.argv[1] if len(sys.argv) > 1 else "quickstart-flow"
    client = PrimeAgentClient()

    print("==> cloning starter flow")
    try:
        examples = client.basic_examples()
        starter = next(
            (e for e in examples if e.get("name") == STARTER), examples[0])
        payload = {
            "name": name,
            "description": f"Clone of '{STARTER}' via sdk-quickstart",
            "access_type": "PRIVATE",
            "data": starter.get("data", {}),
        }
    except Exception as e:
        print(f"    (basic_examples unavailable: {e}; creating empty flow)")
        payload = {
            "name": name,
            "description": "Created by sdk-quickstart",
            "access_type": "PRIVATE",
            "data": {},
        }

    flow = client.create_flow(payload)
    flow_id = flow.get("id", name)
    print(f"==> created flow '{name}' (id={flow_id})")

    print("==> running flow")
    try:
        result = client.run_flow(flow_id, {})
        print(json.dumps(result, indent=2)[:2000])
    except PrimeAgentError as e:
        print(f"    run failed: {e}")
        print("    (expected if no LLM provider key is configured on the server)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
