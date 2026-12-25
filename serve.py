"""Serve the standalone browser demo using only Python's standard library."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).parent))
    with ThreadingHTTPServer(("127.0.0.1", 5001), handler) as server:
        print("Open http://127.0.0.1:5001/preview.html", flush=True)
        server.serve_forever()
