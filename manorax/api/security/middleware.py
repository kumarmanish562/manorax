"""Strict Host, Origin, restricted CORS, and body-size ASGI middleware."""

from __future__ import annotations

from urllib.parse import urlparse

from starlette.types import ASGIApp, Message, Receive, Scope, Send

from manorax.api.config import AppConfig
from manorax.api.errors import sanitized_error_response


def _parse_host_header(raw_host: str, default_port: int) -> tuple[str, int] | None:
    """Parse a strict Host header (hostname[:port] or [::1][:port]); reject malformed values."""
    value = raw_host.strip()
    if not value or any(ch in value for ch in (" ", "\t", "/", "\\", "@", "?", "#", ",")):
        return None
    if value.startswith("["):
        end_bracket = value.find("]")
        if end_bracket <= 1:
            return None
        hostname = value[1:end_bracket].lower()
        remainder = value[end_bracket + 1 :]
        if not remainder:
            return hostname, default_port
        if not remainder.startswith(":") or not remainder[1:].isdigit():
            return None
        port = int(remainder[1:])
        return (hostname, port) if 1 <= port <= 65535 else None

    if value.count(":") > 1:
        return None
    if ":" in value:
        hostname, port_str = value.split(":", 1)
        if not hostname or not port_str.isdigit():
            return None
        port = int(port_str)
        return (hostname.lower(), port) if 1 <= port <= 65535 else None
    return value.lower(), default_port


def _parse_origin_header(raw_origin: str) -> str | None:
    """Normalize an Origin header; reject null, malformed, or path-bearing values."""
    value = raw_origin.strip()
    if not value or value.lower() == "null" or any(ch.isspace() for ch in value) or "," in value:
        return None
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https", "chrome-extension"}:
        return None
    if not parsed.netloc or parsed.path or parsed.params or parsed.query or parsed.fragment:
        return None
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}"


async def _drain_bounded_body(receive: Receive, max_bytes: int = 65536) -> None:
    """Drain small request bodies before early 4xx rejection so HTTP/1.1 clients read the response cleanly."""
    drained = 0
    while drained < max_bytes:
        msg = await receive()
        if msg.get("type") != "http.request":
            break
        chunk = msg.get("body", b"")
        drained += len(chunk)
        if not msg.get("more_body", False):
            break


class LocalSecurityMiddleware:
    """Enforce strict Host, Origin, restricted CORS, and body size limits before routing."""

    def __init__(self, app: ASGIApp, config: AppConfig) -> None:
        self.app = app
        self.config = config

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        raw_headers = scope.get("headers", [])
        host_values = [v.decode("latin-1") for k, v in raw_headers if k.lower() == b"host"]
        if len(host_values) != 1:
            resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Invalid or missing Host header.")
            await resp(scope, receive, send)
            return

        server = scope.get("server")
        bound_port = int(server[1]) if server and len(server) >= 2 and server[1] else self.config.port
        parsed_host = _parse_host_header(host_values[0], bound_port)
        if parsed_host is None:
            resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Malformed Host header.")
            await resp(scope, receive, send)
            return

        hostname, host_port = parsed_host
        if hostname not in self.config.trusted_hosts or host_port != bound_port:
            resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Untrusted Host header.")
            await resp(scope, receive, send)
            return

        origin_values = [v.decode("latin-1") for k, v in raw_headers if k.lower() == b"origin"]
        if len(origin_values) > 1:
            resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Ambiguous Origin header.")
            await resp(scope, receive, send)
            return

        effective_origins = set(self.config.trusted_origins)
        for trusted_host in self.config.trusted_hosts:
            effective_origins.add(f"http://{trusted_host}:{bound_port}")

        validated_origin: str | None = None
        if len(origin_values) == 1:
            normalized_origin = _parse_origin_header(origin_values[0])
            if normalized_origin is None or normalized_origin not in effective_origins:
                resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Untrusted Origin header.")
                await resp(scope, receive, send)
                return
            validated_origin = normalized_origin

        method = scope.get("method", "GET").upper()
        sec_fetch_site = next(
            (v.decode("latin-1").strip().lower() for k, v in raw_headers if k.lower() == b"sec-fetch-site"),
            None,
        )
        if sec_fetch_site == "cross-site":
            await _drain_bounded_body(receive)
            resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Cross-site request rejected.")
            await resp(scope, receive, send)
            return

        if method == "OPTIONS":
            if validated_origin is None:
                resp = sanitized_error_response(403, "AUTHORIZATION_FAILED", "Origin required for CORS preflight.")
                await resp(scope, receive, send)
                return
            await send(
                {
                    "type": "http.response.start",
                    "status": 204,
                    "headers": [
                        (b"access-control-allow-origin", validated_origin.encode("ascii")),
                        (b"access-control-allow-methods", b"GET, POST, OPTIONS"),
                        (b"access-control-allow-headers", b"Content-Type, X-Manorax-Token, X-CSRF-Token"),
                        (b"access-control-allow-credentials", b"false"),
                        (b"access-control-max-age", b"600"),
                        (b"vary", b"Origin"),
                        (b"cache-control", b"no-store"),
                        (b"x-content-type-options", b"nosniff"),
                    ],
                }
            )
            await send({"type": "http.response.body", "body": b""})
            return

        content_length_values = [v.decode("latin-1") for k, v in raw_headers if k.lower() == b"content-length"]
        if len(content_length_values) == 1:
            if not content_length_values[0].strip().isdigit():
                resp = sanitized_error_response(400, "VALIDATION_ERROR", "Invalid Content-Length header.")
                await resp(scope, receive, send)
                return
            declared_len = int(content_length_values[0].strip())
            if declared_len > self.config.max_request_body_bytes:
                if declared_len <= 65536:
                    await _drain_bounded_body(receive)
                resp = sanitized_error_response(413, "PAYLOAD_TOO_LARGE", "Request payload exceeds size limit.")
                await resp(scope, receive, send)
                return

        async def send_with_cors(message: Message) -> None:
            if message["type"] == "http.response.start" and validated_origin is not None:
                headers = list(message.get("headers", []))
                headers.append((b"access-control-allow-origin", validated_origin.encode("ascii")))
                headers.append((b"access-control-allow-credentials", b"false"))
                headers.append((b"vary", b"Origin"))
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, send_with_cors)
