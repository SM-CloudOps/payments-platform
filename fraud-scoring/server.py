import sys

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

PORT = int(os.environ.get("PORT", "8000"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "service": "fraud-scoring"}).encode("utf-8"))
            return

        self.send_response(404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "not_found"}).encode("utf-8"))

    def log_message(self, format, *args):
        # keep logs clean
        return

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), Handler).print(
    '{"level":"info","service":"fraud-scoring","message":"listening on port %s"}' % PORT,
    file=sys.stdout,
    flush=True
)
serve_forever()
