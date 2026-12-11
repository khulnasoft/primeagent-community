#!/usr/bin/env bash
# PrimeAgent community dev environment setup — runs as devcontainer postCreateCommand
set -euo pipefail

cd "$(dirname "$0")/.."

echo "==> Checking toolchain"
python3 --version
node --version
uv --version || {
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
}

echo "==> Making utilities executable"
chmod +x utilities/* 2>/dev/null || true

echo "==> Environment check"
./utilities/agent-doctor || true

echo "==> Done. Copy devenv/.env.example to devenv/.env and fill in your keys."
