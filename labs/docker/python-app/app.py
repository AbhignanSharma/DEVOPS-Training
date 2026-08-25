# Minimal Hello World web server — standard library only, no Flask/deps needed.
# Same behaviour as the Node.js version. Used in the Docker hands-on lab and
# referenced by the GitHub Actions pipeline and the Kubernetes demo.

import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "8080"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._respond(200, "ok")
            return
        host = os.environ.get("HOSTNAME", "local")
        self._respond(200, f"Hello from SAP Scholar DevOps Training! 🚀 (Python) — host: {host}\n")

    def _respond(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

    def log_message(self, *args):
        pass  # quiet logging for a clean demo


def main():
    server = HTTPServer(("", PORT), Handler)
    print(f"Server listening on port {PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
