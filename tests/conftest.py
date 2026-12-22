"""Pytest fixtures for running isolated loopback demo servers."""

from __future__ import annotations

import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Iterator
from contextlib import contextmanager

import pytest
import uvicorn

from fixture.app import create_app


def _find_free_loopback_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


@contextmanager
def run_demo_server(default_variant: str = "v1") -> Iterator[str]:
    """Start an isolated Uvicorn server on 127.0.0.1 and stop it cleanly."""
    port = _find_free_loopback_port()
    app = create_app(default_variant=default_variant)
    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    base_url = f"http://127.0.0.1:{port}"
    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{base_url}/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError(f"Demo server failed to start on {base_url}")

    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


@pytest.fixture(scope="module")
def v1_server_url() -> Iterator[str]:
    """Running V1 demo server URL."""
    with run_demo_server(default_variant="v1") as url:
        yield url


@pytest.fixture(scope="module")
def v2_server_url() -> Iterator[str]:
    """Running V2 demo server URL."""
    with run_demo_server(default_variant="v2") as url:
        yield url


@pytest.fixture()
def server_factory() -> Callable[[str], Iterator[str]]:
    """Factory to launch isolated servers for specific variants."""
    return run_demo_server
