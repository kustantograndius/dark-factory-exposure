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

    def get_token_role(self):
        auth_header = self.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return None
        token = auth_header[7:]
        # Look up token in storage
        # Need to implement storage.get_token_info
        return storage.get_token_role(token)

    def check_auth(self, allowed_roles):
        if self.path in ['/health', '/_test/reset', '/_test/import', '/_test/export']:
            return True
        role = self.get_token_role()
        if not role:
            self.send_error(401, "unauthenticated", "Missing or invalid token")
            return False
        if role not in allowed_roles:
            self.send_error(403, "forbidden", "Insufficient permissions")
            return False
        return True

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
