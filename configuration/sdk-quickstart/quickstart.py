#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""End-to-end quickstart: create a flow and run it.

Usage: python quickstart.py [flow-name]
"""

import json
import sys

from primeagent_client import PrimeAgentClient


def main() -> int:
    name = sys.argv[1] if len(sys.argv) > 1 else "quickstart-flow"
    client = PrimeAgentClient()

    print(f"==> health/config check")
    try:
        print(json.dumps(client.check_config(), indent=2)[:500])
    except Exception as e:  # config endpoint may be empty on some versions
        print(f"    (check-config unavailable: {e})")

    print(f"==> creating flow '{name}'")
    flow = client.create_flow({
        "name": name,
        "description": "Created by sdk-quickstart",
        "access_type": "PRIVATE",
        "data": {},
    })
    print(json.dumps(flow, indent=2)[:500])

    print(f"==> running flow '{name}'")
    result = client.run_flow(name, {})
    print(json.dumps(result, indent=2)[:1000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
