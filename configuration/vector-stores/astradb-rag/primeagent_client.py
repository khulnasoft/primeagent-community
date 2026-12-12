#!/usr/bin/env python3
# Copyright Authors of KhulnaSoft
# SPDX-License-Identifier: Apache-2.0
"""Minimal PrimeAgent REST API client.

Auth (first match wins):
  1. PRIMEAGENT_API_KEY    -> `x-api-key` header
  2. PRIMEAGENT_USERNAME + PRIMEAGENT_PASSWORD
                           -> POST /api/v1/login, Bearer token

Base URL comes from PRIMEAGENT_API_URL (default http://localhost:8080).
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
        self.username = os.environ.get("PRIMEAGENT_USERNAME", "")
        self.password = os.environ.get("PRIMEAGENT_PASSWORD", "")
        self.timeout = timeout
        self.session = requests.Session()
        self._token: Optional[str] = None
        if self.api_key:
            self.session.headers["x-api-key"] = self.api_key

    def _ensure_auth(self) -> None:
        if self.api_key or self._token or not self.username:
            return
        resp = self.session.post(
            f"{self.base_url}/api/v1/login",
            data={"username": self.username, "password": self.password},
            timeout=self.timeout,
        )
        if resp.status_code != 200:
            raise PrimeAgentError(
                f"login failed ({resp.status_code}): {resp.text[:300]}")
        self._token = resp.json()["access_token"]
        self.session.headers["Authorization"] = f"Bearer {self._token}"

    def create_api_key(self, name: str = "primeagent-community") -> str:
        """Create an API key via Bearer auth; returns the raw key."""
        self._ensure_auth()
        resp = self.session.post(
            f"{self.base_url}/api/v1/api_key/",
            json={"name": name}, timeout=self.timeout)
        if resp.status_code != 200:
            raise PrimeAgentError(
                f"create_api_key failed ({resp.status_code}): {resp.text[:300]}")
        key = resp.json()["api_key"]
        self.use_api_key(key)
        return key

    def use_api_key(self, key: str) -> None:
        self.api_key = key
        self.session.headers["x-api-key"] = key

    def _request(self, method: str, path: str,
                 timeout: Optional[float] = None, **kwargs: Any) -> Any:
        self._ensure_auth()
        url = f"{self.base_url}{path}"
        try:
            resp = self.session.request(
                method, url, timeout=timeout or self.timeout, **kwargs)
        except requests.RequestException as e:
            raise PrimeAgentError(f"{method} {path} failed: {e}") from e
        if resp.status_code >= 400:
            # AUTO_LOGIN deployments require x-api-key for some endpoints
            # (e.g. /run). Auto-provision one when we have user credentials.
            if (resp.status_code in (401, 403)
                    and "API key" in resp.text
                    and self.username and not self.api_key):
                self.create_api_key()
                resp = self.session.request(
                    method, url, timeout=timeout or self.timeout, **kwargs)
            if resp.status_code >= 400:
                raise PrimeAgentError(
                    f"{method} {path} -> {resp.status_code}: {resp.text[:500]}")
        if not resp.content:
            return None
        return resp.json()

    # -- flows ---------------------------------------------------------

    def list_flows(self) -> Any:
        return self._request("GET", "/api/v1/flows/")

    def basic_examples(self) -> Any:
        return self._request("GET", "/api/v1/flows/basic_examples/")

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

    def run_flow(self, flow_id_or_name: str, payload: Optional[dict] = None,
                 timeout: float = 300.0) -> Any:
        return self._request(
            "POST", f"/api/v1/run/{flow_id_or_name}",
            json=payload or {}, timeout=timeout)

    def run_flow_advanced(self, flow_id_or_name: str, payload: dict,
                          timeout: float = 300.0) -> Any:
        return self._request(
            "POST", f"/api/v1/run/advanced/{flow_id_or_name}", json=payload,
            timeout=timeout)

    def execute_workflow_v2(self, payload: dict) -> Any:
        return self._request("POST", "/api/v2/workflows", json=payload)

    # -- agentic -------------------------------------------------------

    def assist(self, payload: dict) -> Any:
        return self._request("POST", "/api/v1/agentic/assist", json=payload)

    def check_config(self) -> Any:
        return self._request("GET", "/api/v1/agentic/check-config")
