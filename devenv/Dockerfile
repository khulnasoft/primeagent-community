# syntax=docker/dockerfile:1
# PrimeAgent community dev environment
# Python 3.12 + Node 22 + uv, matching PrimeAgent/DEVELOPMENT.md requirements
FROM python:3.12-slim

ARG NODE_MAJOR=22

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl ca-certificates make jq shellcheck \
    && rm -rf /var/lib/apt/lists/*

# Node.js 22 LTS via NodeSource
RUN curl -fsSL https://deb.nodesource.com/setup_${NODE_MAJOR}.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# uv (Astral) — required by PrimeAgent
RUN curl -LsSf https://astral.sh/uv/install.sh | sh \
    && mv /root/.local/bin/uv /usr/local/bin/uv \
    && mv /root/.local/bin/uvx /usr/local/bin/uvx

WORKDIR /workspace
COPY . .

# Install repo-level tooling; sample deps are installed per-sample
RUN uv --version && node --version && npm --version

CMD ["bash"]
