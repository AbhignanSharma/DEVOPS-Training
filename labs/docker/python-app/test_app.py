# Smoke test — standard library only, runs with `python test_app.py`.
# Starts the server in a thread, hits it, checks responses, exits non-zero on failure.
# This is what the GitHub Actions test step runs.

import sys
import threading
import time
import urllib.request
from http.server import HTTPServer

from app import Handler


def get(path):
    with urllib.request.urlopen(f"http://localhost:8080{path}", timeout=3) as r:
        return r.status, r.read().decode()


def main():
    server = HTTPServer(("", 8080), Handler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    time.sleep(0.5)

    try:
        status, body = get("/")
        assert status == 200, f"root status {status}"
        assert "Hello from SAP Scholar DevOps Training" in body, f"root body {body!r}"

        status, body = get("/health")
        assert status == 200, f"health status {status}"
        assert body == "ok", f"health body {body!r}"

        print("All tests passed")
        code = 0
    except Exception as e:  # noqa: BLE001
        print(f"Test failed: {e}")
        code = 1
    finally:
        server.shutdown()

    sys.exit(code)


if __name__ == "__main__":
    main()
