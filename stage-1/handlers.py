import json
from http.server import BaseHTTPRequestHandler
from storage import Storage
import os

storage = Storage(os.environ.get('DATA_DIR', '/tmp/data'))

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def send_error(self, status, code, message):
        self.send_json(status, {"error": {"code": code, "message": message}})

    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'OK')
        else:
            self.send_error(404, "not_found", "Endpoint not found")

    def do_POST(self):
        if self.path == '/_test/reset':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                # Validation should be here. For now, just resetting.
                storage.data = {
                    "teams": {t['team_id']: t for t in data.get('teams', [])},
                    "deployments": {d['deployment_id']: d for d in data.get('deployments', [])},
                    "advisories": {},
                    "day": 0,
                    "tokens": {
                        "feed": data.get('feed_token'),
                        "scanner": data.get('scanner_token'),
                        "ops": data.get('ops_token')
                    }
                }
                storage._save()
                self.send_response(204)
                self.end_headers()
            except Exception as e:
                self.send_error(422, "validation_failed", str(e))
        else:
            self.send_error(404, "not_found", "Endpoint not found")
