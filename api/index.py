

"""REJ-16 module import diagnostics."""

from http.server import BaseHTTPRequestHandler
from pathlib import Path
import json
import sys
import traceback

ROOT = Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


class handler(BaseHTTPRequestHandler):

    def do_GET(self):
        results = {}

        for module in ("rej16", "assembler.assembler"):
            try:
                __import__(module)
                results[module] = {
                    "status": "success"
                }
            except Exception as exc:
                results[module] = {
                    "status": "failed",
                    "error": str(exc),
                    "traceback": traceback.format_exc()
                }

        response = {
            "name": "REJ-16",
            "diagnostic": "module_imports",
            "results": results
        }

        body = json.dumps(response, indent=2).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
