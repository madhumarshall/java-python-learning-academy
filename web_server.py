from __future__ import annotations

import json
import mimetypes
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from catalog import LearningCatalog
from latest_updates import check_latest_updates
from runtime_tools import execute_topic, inspect_process_flags

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"


class AcademyServer(ThreadingHTTPServer):
    def __init__(self, address: tuple[str, int]) -> None:
        super().__init__(address, AcademyHandler)
        self.catalog = LearningCatalog()
        self.shutdown_requested = threading.Event()


class AcademyHandler(BaseHTTPRequestHandler):
    server: AcademyServer

    def log_message(self, format: str, *args: Any) -> None:
        print(f"{self.client_address[0]} - {format % args}")

    def _json(self, status: int, value: Any) -> None:
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/api/catalog":
            self._json(
                200,
                [topic.to_dict() for topic in self.server.catalog.all_topics],
            )
            return
        if path == "/api/latest":
            self._json(200, check_latest_updates())
            return
        if path == "/" or path == "/index.html":
            self._file(STATIC / "index.html")
            return
        if path.startswith("/static/"):
            candidate = (STATIC / path.removeprefix("/static/")).resolve()
            try:
                candidate.relative_to(STATIC.resolve())
            except ValueError:
                self.send_error(403)
                return
            self._file(candidate)
            return
        self.send_error(404)

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        size = int(self.headers.get("Content-Length", "0"))
        if size > 100_000:
            self._json(413, {"error": "Request is too large."})
            return
        body = json.loads(self.rfile.read(size) or b"{}")
        if path == "/api/run":
            language = str(body.get("language", ""))
            identifier = str(body.get("id", ""))
            try:
                topic = self.server.catalog.get(language, identifier)
            except KeyError:
                self._json(404, {"error": "Unknown topic."})
                return
            self._json(200, execute_topic(topic))
            return
        if path == "/api/inspect-flags":
            language = str(body.get("language", ""))
            if language not in {"java", "python"}:
                self._json(400, {"error": "language must be java or python"})
                return
            self._json(200, inspect_process_flags(language))
            return
        if path == "/api/quit":
            self.server.shutdown_requested.set()
            self._json(200, {"ok": True})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        self.send_error(404)

    def _file(self, path: Path) -> None:
        if not path.is_file():
            self.send_error(404)
            return
        content = path.read_bytes()
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", content_type + ("; charset=utf-8" if content_type.startswith("text/") else ""))
        self.send_header("Content-Length", str(len(content)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(content)
