import json
import os
from wsgiref.simple_server import make_server

equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    {"id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]
contador = 4

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")

def application(environ, start_response):
    global contador

    path = environ.get("PATH_INFO", "/")
    method = environ["REQUEST_METHOD"]

    if path == "/":
        path = "/static/index.html"

    if path.startswith("/static/"):
        file_path = path.replace("/static/", "")
        full_path = os.path.join(STATIC_DIR, file_path)

        if os.path.isfile(full_path):
            ext = full_path.split(".")[-1]
            content_type = {
                "html": "text/html",
                "css": "text/css",
                "js": "application/javascript",
                "png": "image/png",
                "jpg": "image/jpeg"
            }.get(ext, "text/plain")

            start_response("200 OK", [("Content-Type", content_type)])
            with open(full_path, "rb") as f:
                return [f.read()]

        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Archivo no encontrado"]

    if path == "/equipos" and method == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode()]

    if path == "/equipos" and method == "POST":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length)
        data = json.loads(body)

        nuevo = {
            "id": contador,
            "nombre": data["nombre"],
            "ciudad": data["ciudad"],
            "nivelAtaque": data["nivelAtaque"],
            "nivelDefensa": data["nivelDefensa"]
        }
        equipos.append(nuevo)
        contador += 1

        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo).encode()]

    if path.startswith("/equipos/") and method == "GET":
        try:
            id_equipo = int(path.split("/")[-1])
        except:
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

        for equipo in equipos:
            if equipo["id"] == id_equipo:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo).encode()]

        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Equipo no encontrado"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no valida"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, application)
    print("Servidor en http://localhost:8000")
    server.serve_forever()
