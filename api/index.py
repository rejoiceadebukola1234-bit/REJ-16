
"""REJ-16 API entry point for Vercel."""

from http.server import BaseHTTPRequestHandler
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rej16 import CPU
from assembler.assembler import assemble


class handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_json(200, {"message": "OK"})

    def do_GET(self):
        if self.path == "/api" or self.path == "/api/":
            self.send_json(200, {
                "name": "REJ-16",
                "version": "0.1.0",
                "status": "online",
                "message": "REJ-16 Microprocessor API is running."
            })
            return

        self.send_json(404, {"error": "Endpoint not found."})

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 100000:
                self.send_json(400, {"error": "Invalid request size."})
                return

            data = json.loads(self.rfile.read(length))
            source = data.get("source", "")

            if not isinstance(source, str) or not source.strip():
                self.send_json(400, {"error": "Assembly source is required."})
                return

            if len(source) > 50000:
                self.send_json(400, {"error": "Assembly source is too long."})
                return

            result = assemble(source)

            cpu = CPU()
            cpu.load_program(result.machine_code)
            execution = cpu.run(max_steps=10000)

            self.send_json(200, {
                "name": "REJ-16",
                "machine_code": result.machine_code.hex(),
                "words": [f"0x{word:04X}" for word in result.words],
                "labels": result.labels,
                "execution": execution,
                "snapshot": cpu.snapshot()
            })

        except Exception as exc:
            self.send_json(400, {
                "error": str(exc),
                "status": "failed"
            })
