from wsgiref.simple_server import make_server
from libros import application

server = make_server("localhost", 8000, application)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()
