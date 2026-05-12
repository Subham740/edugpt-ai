from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"


def build_no_data_answer(message):
    return (
        "No verified local agriculture dataset is loaded for this request.\n\n"
        "The demo/fake advisory data has been removed. To generate a real answer, load trusted local files first:\n"
        "- district weather cache\n"
        "- soil health card or lab report data\n"
        "- official crop calendar and treatment guide PDFs\n"
        "- mandi price cache\n"
        "- government scheme documents\n\n"
        f"Request received: {message}"
    )


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND), **kwargs)

    def _json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            self._json(
                {
                    "status": "ok",
                    "mode": "offline",
                    "offline_first": True,
                    "external_sync_enabled": False,
                    "services": {
                        "ollama": False,
                        "sqlite_fallback": True,
                        "local_documents": False,
                        "local_knowledge_base": False,
                    },
                }
            )
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/chat":
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            try:
                message = json.loads(raw.decode("utf-8")).get("message", "")
            except json.JSONDecodeError:
                message = ""
            self._json(
                {
                    "answer": build_no_data_answer(message),
                    "model": "local-no-data-mode",
                    "offline": True,
                    "sources": [],
                    "degraded": True,
                }
            )
            return
        self._json({"detail": "Not found"}, status=404)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 3000), Handler)
    print("AgriSense AI local demo running at http://127.0.0.1:3000")
    server.serve_forever()
