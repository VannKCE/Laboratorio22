from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class Handler(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path == "/suma":
            length = int(self.headers["Content-Length"])
            body = self.rfile.read(length)
            data = json.loads(body)

            resultado = data["a"] + data["b"]

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"resultado": resultado}).encode())
        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("localhost", 8000), )
print("Servidor suma en http://localhost:8000")
server.serve_forever()
