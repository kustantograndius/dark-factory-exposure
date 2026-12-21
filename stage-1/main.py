from http.server import HTTPServer
from handlers import Handler
import os

PORT = int(os.environ.get('PORT', 8080))

def run():
    server = HTTPServer(('', PORT), Handler)
    server.serve_forever()

if __name__ == '__main__':
    run()
