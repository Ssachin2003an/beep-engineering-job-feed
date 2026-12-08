
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from pathlib import Path

from jobfeed.feed import load, search


BASE_DIR = Path(__file__).resolve().parent
JOBS_FILE = BASE_DIR / "data" / "jobs.json"


class JobHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_json(404, {"error": "Route not found"})
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        query = params.get("q", [None])[0]

        try:
            jobs = load(str(JOBS_FILE))

            results = search(
                jobs,
                city=city,
                role_contains=query,
                fresher_only=True
            )

            self.send_json(200, {
                "count": len(results),
                "jobs": results
            })

        except (OSError, ValueError, KeyError) as error:
            self.send_json(500, {
                "error": "Unable to load jobs",
                "details": str(error)
            })

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")

        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def log_message(self, format, *args):
        print(f"{self.client_address[0]} - {format % args}")


if __name__ == "__main__":
    host = "0.0.0.0"
    port = int(os.environ.get("PORT", 8000))

    server = ThreadingHTTPServer((host, port), JobHandler)

    print(f"Job Feed API running on {host}:{port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.server_close()
