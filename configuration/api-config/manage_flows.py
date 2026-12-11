#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Flow CRUD CLI for PrimeAgent — manage flows as JSON files.

Usage:
  manage_flows.py list
  manage_flows.py get <flow>
  manage_flows.py create <flow.json>
  manage_flows.py update <flow> <flow.json>
  manage_flows.py delete <flow>
  manage_flows.py run <flow> [input.json]
  manage_flows.py sync [flows-dir]   # create-or-update all *.json
"""

import json
import sys
from pathlib import Path

from primeagent_client import PrimeAgentClient, PrimeAgentError

FLOWS_DIR = Path(__file__).parent / "flows"


def load_json(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def flow_name(payload: dict, fallback: str) -> str:
    return payload.get("name") or payload.get("endpoint_name") or fallback


def find_flow_id(client: PrimeAgentClient, name: str) -> str:
    flows = client.list_flows()
    items = flows if isinstance(flows, list) else flows.get("flows", flows.get("items", []))
    for f in items:
        if f.get("name") == name or f.get("id") == name or f.get("endpoint_name") == name:
            return f.get("id")
    raise PrimeAgentError(f"flow '{name}' not found")


def cmd_sync(client: PrimeAgentClient, directory: Path) -> int:
    for path in sorted(directory.glob("*.json")):
        payload = load_json(str(path))
        name = flow_name(payload, path.stem)
        try:
            fid = find_flow_id(client, name)
            client.update_flow(fid, payload)
            print(f"updated {name} ({fid})")
        except PrimeAgentError:
            client.create_flow(payload)
            print(f"created {name}")
    return 0


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd, args = sys.argv[1], sys.argv[2:]
    client = PrimeAgentClient()

    try:
        if cmd == "list":
            print(json.dumps(client.list_flows(), indent=2))
        elif cmd == "get":
            print(json.dumps(client.get_flow(args[0]), indent=2))
        elif cmd == "create":
            print(json.dumps(client.create_flow(load_json(args[0])), indent=2))
        elif cmd == "update":
            fid = find_flow_id(client, args[0])
            print(json.dumps(client.update_flow(fid, load_json(args[1])), indent=2))
        elif cmd == "delete":
            fid = find_flow_id(client, args[0])
            print(json.dumps(client.delete_flow(fid), indent=2))
        elif cmd == "run":
            payload = load_json(args[1]) if len(args) > 1 else {}
            fid = find_flow_id(client, args[0])
            print(json.dumps(client.run_flow(fid, payload), indent=2))
        elif cmd == "sync":
            return cmd_sync(client, Path(args[0]) if args else FLOWS_DIR)
        else:
            print(f"unknown command: {cmd}\n{__doc__}")
            return 2
    except PrimeAgentError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
