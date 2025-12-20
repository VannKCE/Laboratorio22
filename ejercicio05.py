from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class Servidor(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>HTML estatico</h1>")

        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"msg": "Hola"}).encode())

        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("localhost", 8000), Servidor)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()

