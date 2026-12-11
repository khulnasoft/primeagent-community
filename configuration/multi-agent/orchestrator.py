#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Sequential multi-flow orchestrator.

Reads a team.json (see team.json for schema), runs each stage's flow via
the PrimeAgent API, and feeds each stage's output into the next as
context.

Usage: python orchestrator.py team.json [input-text]
"""

import json
import sys

from primeagent_client import PrimeAgentClient


def run_stage(client: PrimeAgentClient, flow: str, context: str) -> dict:
    payload = {"input_request": context, "context": context}
    result = client.run_flow(flow, payload)
    # normalize: result may be dict or wrap the real payload differently
    return result if isinstance(result, dict) else {"raw": result}


def stage_output(result: dict) -> str:
    for key in ("output", "response", "result", "text", "message"):
        if key in result:
            return str(result[key])
    return json.dumps(result)


def resolve_flow_ids(client: PrimeAgentClient, team: dict) -> dict:
    """Map stage flow names/endpoint_names to flow ids via list_flows."""
    flows = client.list_flows()
    items = flows if isinstance(flows, list) else flows.get(
        "flows", flows.get("items", []))
    by_key = {}
    for f in items:
        for k in (f.get("id"), f.get("name"), f.get("endpoint_name")):
            if k:
                by_key[k] = f.get("id")
    resolved = {}
    for stage in team["stages"]:
        flow = stage["flow"]
        resolved[stage["name"]] = by_key.get(flow, flow)
    return resolved


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    team = json.load(open(sys.argv[1]))
    context = sys.argv[2] if len(sys.argv) > 2 else ""

    client = PrimeAgentClient()
    flow_ids = resolve_flow_ids(client, team)
    outputs = {}
    for stage in team["stages"]:
        name = stage["name"]
        flow = flow_ids[name]
        src = stage.get("input_from", "previous")
        stage_input = context if src == "user" else outputs.get("__prev__", "")
        print(f"==> stage '{name}' -> flow '{flow}'")
        result = run_stage(client, flow, stage_input)
        outputs[name] = result
        outputs["__prev__"] = stage_output(result)
        print(f"    output: {outputs['__prev__'][:200]}")

    final = team["stages"][-1]["name"]
    print("\n=== final result ===")
    print(json.dumps(outputs[final], indent=2)[:2000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
