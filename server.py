
from http.server import HTTPServer, BaseHTTPRequestHandler


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):

        self.send_response(200)

        self.send_header("Content-Type", "text/plain")

        self.end_headers()

        self.wfile.write(b"Hello! My Python server is running.")


server = HTTPServer(("localhost", 8000), MyServer)

print("Server running at http://localhost:8000")

server.serve_forever()
