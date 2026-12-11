#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Minimal provider key check using stdlib urllib only.

Usage: check_provider.py <openai|anthropic|google>
"""

import json
import os
import sys
import urllib.request

CHECKS = {
    "openai": {
        "env": "OPENAI_API_KEY",
        "url": "https://api.openai.com/v1/models",
        "auth": lambda k: {"Authorization": f"Bearer {k}"},
    },
    "anthropic": {
        "env": "ANTHROPIC_API_KEY",
        "url": "https://api.anthropic.com/v1/models",
        "auth": lambda k: {
            "x-api-key": k,
            "anthropic-version": "2023-06-01",
        },
    },
    "google": {
        "env": "GOOGLE_API_KEY",
        "url": "https://generativelanguage.googleapis.com/v1beta/models",
        "auth": lambda k: {},
        "key_param": True,
    },
}


def check(name: str) -> int:
    cfg = CHECKS[name]
    key = os.environ.get(cfg["env"], "")
    if not key:
        print(f"{name}: {cfg['env']} not set", file=sys.stderr)
        return 2
    url = cfg["url"]
    if cfg.get("key_param"):
        url += f"?key={key}"
    req = urllib.request.Request(url, headers=cfg["auth"](key))
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(f"{name}: OK (HTTP {resp.status})")
            return 0
    except urllib.error.HTTPError as e:
        print(f"{name}: HTTP {e.code} — {e.read().decode()[:200]}",
              file=sys.stderr)
        return 1


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in CHECKS:
        print(f"usage: {sys.argv[0]} <{'|'.join(CHECKS)}>", file=sys.stderr)
        sys.exit(2)
    sys.exit(check(sys.argv[1]))
