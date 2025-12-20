import json

libros = []
contador = 1

def application(environ, start_response):
    global contador

    path = environ.get("PATH_INFO", "")
    method = environ["REQUEST_METHOD"]

    if path == "/libros" and method == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode()]

    if path == "/libros" and method == "POST":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length)
        data = json.loads(body)

        libro = {
            "id": contador,
            "titulo": data["titulo"],
            "autor": data["autor"],
            "anio": data["anio"]
        }

        libros.append(libro)
        contador += 1

        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(libro).encode()]

    if path.startswith("/libros/") and method == "GET":
        try:
            id_libro = int(path.split("/")[-1])
        except:
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

        for libro in libros:
            if libro["id"] == id_libro:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro).encode()]

        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Libro no encontrado"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no valida"]
