#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent


class LocalSaveHandler(SimpleHTTPRequestHandler):
    server_version = "SlideSkillServer/0.1"

    def __init__(self, *args, directory: str | None = None, **kwargs):
        super().__init__(*args, directory=str(ROOT if directory is None else directory), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(HTTPStatus.NO_CONTENT)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            self._send_json(
                HTTPStatus.OK,
                {
                    "ok": True,
                    "root": str(ROOT),
                    "cwd": os.getcwd(),
                    "save_api": True,
                },
            )
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/save":
            self._handle_save_one()
            return
        if self.path == "/api/save-bundle":
            self._handle_save_bundle()
            return
        self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Unknown API route"})

    def _handle_save_one(self):
        payload = self._read_json()
        if payload is None:
            return
        try:
            saved = self._save_entry(payload)
        except ValueError as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": str(exc)})
            return
        self._send_json(HTTPStatus.OK, {"ok": True, "saved": saved})

    def _handle_save_bundle(self):
        payload = self._read_json()
        if payload is None:
            return
        entries = payload.get("entries")
        if not isinstance(entries, list) or not entries:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": "entries must be a non-empty array"})
            return
        saved = []
        try:
            for entry in entries:
                saved.append(self._save_entry(entry))
        except ValueError as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": str(exc), "saved": saved})
            return
        self._send_json(HTTPStatus.OK, {"ok": True, "saved": saved, "count": len(saved)})

    def _read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        raw = self.rfile.read(length) if length > 0 else b""
        try:
            return json.loads(raw.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": "Invalid JSON body"})
            return None

    def _save_entry(self, entry: dict):
        filename = entry.get("filename")
        content = entry.get("content", "")
        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("filename is required")
        if not isinstance(content, str):
            raise ValueError("content must be a string")

        resolved = self._resolve_output_path(filename)
        resolved.parent.mkdir(parents=True, exist_ok=True)
        resolved.write_text(content, encoding="utf-8")
        return {
            "filename": filename,
            "path": str(resolved),
            "bytes": len(content.encode("utf-8")),
        }

    def _resolve_output_path(self, relative_name: str) -> Path:
        candidate = (ROOT / relative_name).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError as exc:
            raise ValueError("filename must stay inside the workspace") from exc
        return candidate

    def _send_json(self, status: HTTPStatus, payload: dict):
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def parse_args():
    parser = argparse.ArgumentParser(description="Serve the html-slides-skill assets with local save APIs.")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind")
    return parser.parse_args()


def main():
    args = parse_args()
    server = ThreadingHTTPServer((args.host, args.port), LocalSaveHandler)
    print(f"Serving {ROOT} on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
