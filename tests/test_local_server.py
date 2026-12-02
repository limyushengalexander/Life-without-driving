"""The loopback demo must recover from unused browser connections."""

from contextlib import contextmanager
from http.client import HTTPConnection
import importlib.util
from pathlib import Path
from queue import Queue
import socket
from threading import Thread
import time

import pytest


@pytest.fixture
def serve_module():
    path = Path(__file__).resolve().parent.parent / "scripts" / "serve.py"
    spec = importlib.util.spec_from_file_location("local_demo_server", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ok_app(environ, start_response):
    body = b"local test response"
    start_response("200 OK", [("Content-Type", "text/plain"), ("Content-Length", str(len(body)))])
    return [body]


@contextmanager
def running_server(module, monkeypatch, app=ok_app):
    server = module.create_server(app, port=0)
    accepted = Queue()
    original_get_request = server.get_request

    def record_accept():
        request, address = original_get_request()
        accepted.put(address)
        return request, address

    monkeypatch.setattr(server, "get_request", record_accept)
    thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    try:
        yield server, accepted
    finally:
        # Each test closes its clients before shutdown, including on assertion failure.
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()
        assert not thread.is_alive()


def get_response(server):
    client = HTTPConnection(*server.server_address, timeout=5)
    try:
        client.request("GET", "/")
        response = client.getresponse()
        return response.status, response.read()
    finally:
        client.close()


def test_local_server_serves_complete_request(serve_module, monkeypatch):
    with running_server(serve_module, monkeypatch) as (server, _):
        assert server.server_address[0] == "127.0.0.1"
        assert get_response(server) == (200, b"local test response")


@pytest.mark.parametrize("unfinished", [
    pytest.param(b"", id="idle-browser-connection"),
    pytest.param(b"GET / HTTP/1.1\r\nHost: localhost\r\n", id="unfinished-headers"),
])
def test_idle_connection_does_not_block_later_request(serve_module, monkeypatch, capsys, unfinished):
    with running_server(serve_module, monkeypatch) as (server, accepted):
        with socket.create_connection(server.server_address, timeout=5) as idle:
            if unfinished:
                idle.sendall(unfinished)
            # Wait until this socket is accepted, so the second request cannot win a race.
            assert accepted.get(timeout=2) == idle.getsockname()
            assert get_response(server) == (200, b"local test response")
            assert idle.recv(1) == b""  # The server expired it while our client kept it open.
    assert "Traceback" not in capsys.readouterr().err


def test_socket_timeout_does_not_limit_application_runtime(serve_module, monkeypatch):
    monkeypatch.setattr(serve_module.LocalRequestHandler, "timeout", 0.1)

    def slow_app(environ, start_response):
        time.sleep(0.25)  # Longer than the socket timeout; no socket read is pending here.
        return ok_app(environ, start_response)

    with running_server(serve_module, monkeypatch, slow_app) as (server, _):
        assert get_response(server) == (200, b"local test response")
