#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Minimal PrimeAgent REST API client.

Auth: `x-api-key` header (see PrimeAgent docs/openapi/openapi.json).
Base URL and key come from PRIMEAGENT_API_URL / PRIMEAGENT_API_KEY.
"""

import os
from typing import Any, Optional

import requests


class PrimeAgentError(Exception):
    pass


class PrimeAgentClient:
    def __init__(
        self,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        timeout: float = 30.0,
    ) -> None:
        self.base_url = (base_url or os.environ.get(
            "PRIMEAGENT_API_URL", "http://localhost:8080")).rstrip("/")
        self.api_key = api_key or os.environ.get("PRIMEAGENT_API_KEY", "")
        self.timeout = timeout
        self.session = requests.Session()
        if self.api_key:
            self.session.headers["x-api-key"] = self.api_key

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        url = f"{self.base_url}{path}"
        resp = self.session.request(
            method, url, timeout=self.timeout, **kwargs)
        if resp.status_code >= 400:
            raise PrimeAgentError(
                f"{method} {path} -> {resp.status_code}: {resp.text[:500]}")
        if not resp.content:
            return None
        return resp.json()

    # -- flows ---------------------------------------------------------

    def list_flows(self) -> Any:
        return self._request("GET", "/api/v1/flows/")

    def get_flow(self, flow_id_or_name: str) -> Any:
        return self._request("GET", f"/api/v1/flows/{flow_id_or_name}")

    def create_flow(self, payload: dict) -> Any:
        return self._request(
            "POST", "/api/v1/flows/", json=payload)

    def update_flow(self, flow_id: str, payload: dict) -> Any:
        return self._request(
            "PATCH", f"/api/v1/flows/{flow_id}", json=payload)

    def delete_flow(self, flow_id: str) -> Any:
        return self._request("DELETE", f"/api/v1/flows/{flow_id}")

    # -- execution -----------------------------------------------------

    def run_flow(self, flow_id_or_name: str, payload: Optional[dict] = None) -> Any:
        return self._request(
            "POST", f"/api/v1/run/{flow_id_or_name}",
            json=payload or {})

    def run_flow_advanced(self, flow_id_or_name: str, payload: dict) -> Any:
        return self._request(
            "POST", f"/api/v1/run/advanced/{flow_id_or_name}", json=payload)

    def execute_workflow_v2(self, payload: dict) -> Any:
        return self._request("POST", "/api/v2/workflows", json=payload)

    # -- agentic -------------------------------------------------------

    def assist(self, payload: dict) -> Any:
        return self._request("POST", "/api/v1/agentic/assist", json=payload)

    def check_config(self) -> Any:
        return self._request("GET", "/api/v1/agentic/check-config")
