
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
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


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), JobHandler)

    print("Job Feed API running at http://localhost:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
    finally:
        server.server_close()
