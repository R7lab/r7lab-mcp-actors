#!/usr/bin/env python3
"""Zero-dependency Python CLI & Stdio-to-Streamable-HTTP MCP bridge for R7Lab MCP.

Connects to https://r7ai.xyz/mcp (20 free pure-HTTP tools covering Web3 safety,
DeFi yields, gas, stablecoin pegs, crypto sentiment, ENS/SNS, prediction markets,
Korea Kimchi Premium, YC startups, TrustMRR, HN, Substack, Podcasts, arXiv,
App/Extension stores, Naver, Musinsa, and GEO/AEO/PQC TLS audits).

License: MIT (https://github.com/R7lab/r7lab-mcp-actors/blob/main/LICENSE)
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

__version__ = "1.8.0"
DEFAULT_MCP_URL = "https://r7ai.xyz/mcp"
DEFAULT_TIMEOUT = 35
USER_AGENT = f"r7lab-mcp-cli/{__version__}"


class MCPClientError(RuntimeError):
    """Raised when an upstream MCP request fails."""

    def __init__(self, message: str, status_code: Optional[int] = None, code: int = -32000):
        super().__init__(message)
        self.status_code = status_code
        self.code = code


def _parse_sse_messages(raw_text: str) -> List[Dict[str, Any]]:
    """Extract JSON-RPC objects from a text/event-stream (SSE) payload."""
    messages: List[Dict[str, Any]] = []
    data_lines: List[str] = []

    def flush() -> None:
        if not data_lines:
            return
        payload = "\n".join(data_lines).strip()
        data_lines.clear()
        if not payload or payload == "[DONE]":
            return
        try:
            obj = json.loads(payload)
        except json.JSONDecodeError:
            return
        if isinstance(obj, dict):
            messages.append(obj)
        elif isinstance(obj, list):
            messages.extend(item for item in obj if isinstance(item, dict))

    for line in raw_text.splitlines():
        if line == "":
            flush()
        elif line.startswith(":"):
            continue
        elif line.startswith("data:"):
            data_lines.append(line[5:].lstrip(" "))
    flush()
    return messages


class StreamableHTTPMCPClient:
    """Minimal stdlib-only client for MCP Streamable HTTP transport."""

    def __init__(
        self,
        url: str = DEFAULT_MCP_URL,
        timeout: int = DEFAULT_TIMEOUT,
        retries: int = 1,
        retry_delay: float = 3.0,
    ) -> None:
        self.url = url
        self.timeout = timeout
        self.retries = retries
        self.retry_delay = retry_delay
        self.session_id: Optional[str] = None
        self._next_id = 1

    def _headers(self) -> Dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        return headers

    def _decode_response(
        self, content_type: str, body: bytes
    ) -> List[Dict[str, Any]]:
        if not body:
            return []
        text = body.decode("utf-8", errors="replace").strip()
        if not text:
            return []
        if "text/event-stream" in content_type.lower() or text.startswith("data:") or text.startswith("event:"):
            return _parse_sse_messages(text)
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as exc:
            raise MCPClientError(f"Invalid JSON response from server: {exc}") from exc
        if isinstance(parsed, dict):
            return [parsed]
        if isinstance(parsed, list):
            return [item for item in parsed if isinstance(item, dict)]
        raise MCPClientError("Unexpected JSON payload type from server")

    def post(self, payload: Dict[str, Any]) -> Tuple[int, List[Dict[str, Any]]]:
        data = json.dumps(payload).encode("utf-8")
        last_err: Optional[Exception] = None

        for attempt in range(self.retries + 1):
            req = urllib.request.Request(
                self.url,
                data=data,
                headers=self._headers(),
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    status = resp.getcode()
                    sid = resp.headers.get("Mcp-Session-Id")
                    if sid:
                        self.session_id = sid
                    content_type = resp.headers.get("Content-Type", "")
                    body = resp.read()
                    return status, self._decode_response(content_type, body)
            except urllib.error.HTTPError as exc:
                sid = exc.headers.get("Mcp-Session-Id") if exc.headers else None
                if sid:
                    self.session_id = sid
                content_type = exc.headers.get("Content-Type", "") if exc.headers else ""
                body = exc.read() if hasattr(exc, "read") else b""
                if exc.code in (502, 503, 504) and attempt < self.retries:
                    last_err = exc
                    time.sleep(self.retry_delay)
                    continue
                if body:
                    try:
                        msgs = self._decode_response(content_type, body)
                        if msgs and any("error" in m for m in msgs):
                            return exc.code, msgs
                    except MCPClientError:
                        pass
                snippet = body.decode("utf-8", errors="replace")[:300].strip()
                msg = f"HTTP {exc.code}: {exc.reason}"
                if snippet:
                    msg += f" ({snippet})"
                raise MCPClientError(msg, status_code=exc.code) from exc
            except (
                ConnectionResetError,
                BrokenPipeError,
                http.client.RemoteDisconnected,
                urllib.error.URLError,
            ) as exc:
                last_err = exc
                if attempt < self.retries:
                    time.sleep(self.retry_delay)
                    continue
                raise MCPClientError(f"Network error contacting {self.url}: {exc}") from exc

        raise MCPClientError(f"Request failed: {last_err}")

    def call_method(
        self, method: str, params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        req_id = self._next_id
        self._next_id += 1
        payload: Dict[str, Any] = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params is not None:
            payload["params"] = params
        _, messages = self.post(payload)
        if not messages:
            raise MCPClientError(f"Empty response for method '{method}'")
        # Match by id when multiple SSE messages are returned.
        for msg in messages:
            if msg.get("id") == req_id:
                return msg
        return messages[-1]


def _first_sentence(text: str, max_len: int = 110) -> str:
    clean = " ".join((text or "").split())
    if not clean:
        return ""
    for sep in (". ", "; "):
        idx = clean.find(sep)
        if 20 <= idx <= max_len:
            return clean[: idx + 1]
    if len(clean) <= max_len:
        return clean
    return clean[: max_len - 1].rstrip() + "…"


def cmd_list(client: StreamableHTTPMCPClient, as_json: bool = False) -> int:
    resp = client.call_method("tools/list", {})
    if "error" in resp:
        print(json.dumps(resp["error"], indent=2, ensure_ascii=False), file=sys.stderr)
        return 1
    tools = resp.get("result", {}).get("tools", [])
    if as_json:
        print(json.dumps(tools, indent=2, ensure_ascii=False))
        return 0
    print(f"R7Lab MCP Tools ({len(tools)} total) — {client.url}\n")
    width = max((len(t.get("name", "")) for t in tools), default=20)
    for idx, tool in enumerate(tools, 1):
        name = tool.get("name", "")
        summary = _first_sentence(tool.get("description", ""))
        print(f"{idx:2d}. {name.ljust(width)}  {summary}")
    return 0


def cmd_tool(
    client: StreamableHTTPMCPClient, tool_name: str, raw_args: str
) -> int:
    try:
        parsed_args = json.loads(raw_args)
    except json.JSONDecodeError as exc:
        print(f"Error: invalid --args JSON: {exc}", file=sys.stderr)
        return 2
    if not isinstance(parsed_args, dict):
        print("Error: --args must decode to a JSON object", file=sys.stderr)
        return 2

    resp = client.call_method(
        "tools/call", {"name": tool_name, "arguments": parsed_args}
    )
    if "error" in resp:
        print(json.dumps(resp, indent=2, ensure_ascii=False))
        return 1
    result = resp.get("result", resp)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if isinstance(result, dict) and result.get("isError") else 0


def _write_jsonrpc(obj: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n")
    sys.stdout.flush()


def _error_response(req_id: Any, code: int, message: str) -> Dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": code, "message": message},
    }


def cmd_stdio(client: StreamableHTTPMCPClient) -> int:
    """Run a line-delimited JSON-RPC 2.0 stdio bridge to the remote HTTP MCP server."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            _write_jsonrpc(_error_response(None, -32700, f"Parse error: {exc}"))
            continue

        if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or "method" not in msg:
            req_id = msg.get("id") if isinstance(msg, dict) else None
            _write_jsonrpc(_error_response(req_id, -32600, "Invalid JSON-RPC 2.0 request"))
            continue

        method = msg.get("method")
        has_id = "id" in msg and msg.get("id") is not None
        req_id = msg.get("id")

        if method == "ping":
            if has_id:
                _write_jsonrpc({"jsonrpc": "2.0", "id": req_id, "result": {}})
            continue

        try:
            _, responses = client.post(msg)
        except MCPClientError as exc:
            if has_id:
                _write_jsonrpc(_error_response(req_id, exc.code, str(exc)))
            continue
        except Exception as exc:  # pragma: no cover - defensive stdio guard
            if has_id:
                _write_jsonrpc(_error_response(req_id, -32603, f"Internal error: {exc}"))
            continue

        if not has_id:
            # Notifications never emit a stdout response.
            continue

        if not responses:
            _write_jsonrpc(_error_response(req_id, -32000, "Empty response from remote MCP server"))
            continue

        matched = False
        for resp in responses:
            if resp.get("id") == req_id:
                _write_jsonrpc(resp)
                matched = True
        if not matched:
            _write_jsonrpc(responses[-1])

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="r7lab-mcp",
        description="Zero-dependency CLI and stdio-to-HTTP bridge for R7Lab MCP (https://r7ai.xyz/mcp).",
    )
    parser.add_argument(
        "--url",
        default=os.environ.get("R7LAB_MCP_URL", DEFAULT_MCP_URL),
        help=f"Streamable-HTTP MCP endpoint URL (default: {DEFAULT_MCP_URL})",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT,
        help=f"HTTP timeout in seconds (default: {DEFAULT_TIMEOUT})",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--list",
        action="store_true",
        help="List all tools available on the MCP server.",
    )
    mode.add_argument(
        "--tool",
        metavar="NAME",
        help="Invoke a specific MCP tool via tools/call.",
    )
    mode.add_argument(
        "--stdio",
        action="store_true",
        help="Run a JSON-RPC 2.0 stdio bridge for Claude Desktop, Cursor, Windsurf, or Cline.",
    )

    parser.add_argument(
        "--args",
        default="{}",
        metavar="JSON",
        help="JSON object of arguments for --tool (default: '{}').",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print raw JSON array when used with --list.",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    client = StreamableHTTPMCPClient(url=args.url, timeout=args.timeout)

    try:
        if args.stdio:
            return cmd_stdio(client)
        if args.list:
            return cmd_list(client, as_json=args.json)
        return cmd_tool(client, args.tool, args.args)
    except MCPClientError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
