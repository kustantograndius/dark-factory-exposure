import unittest
import os
import shutil
import tempfile
import json
import threading
import time
from http.server import HTTPServer
import sys

if 'stage-1' not in sys.path:
    sys.path.insert(0, 'stage-1')

import handlers
from storage import Storage
from main import run

class TestServiceIntegration(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        os.environ['DATA_DIR'] = self.test_dir
        os.environ['PORT'] = '0' # let OS pick port? Wait, main.py uses PORT env or default. Let's patch main or use specific port.
        os.environ['PORT'] = '8998'
        
        handlers.storage = Storage(self.test_dir)
        
        # Start server in thread
        self.server = HTTPServer(('127.0.0.1', 8998), handlers.Handler)
        self.server_thread = threading.Thread(target=self.server.serve_forever)
        self.server_thread.daemon = True
        self.server_thread.start()
        time.sleep(0.1)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.server_thread.join(timeout=1)
        shutil.rmtree(self.test_dir)

    def test_health(self):
        import urllib.request
        req = urllib.request.urlopen('http://127.0.0.1:8998/health')
        self.assertEqual(req.status, 200)
        self.assertEqual(req.read().decode(), 'OK')

    def test_unauthorized(self):
        import urllib.request
        req = urllib.request.Request('http://127.0.0.1:8998/', method='GET')
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 404)

if __name__ == '__main__':
    unittest.main()
