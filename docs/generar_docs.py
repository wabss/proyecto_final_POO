"""Genera la documentación web con pydoc. Se ejecuta con: python docs/generar_docs.py"""
import os
import pydoc
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA = os.path.join(RAIZ, "docs", "pydoc")

MODULOS = [
    "run",
    "src.app.models.cancion",
    "src.app.models.playlist",
    "src.app.models.modos_reproduccion",
    "src.app.models.fabrica_modos",
    "src.app.models.reproductor",
    "src.app.controllers.inicio_controller",
    "src.app.controllers.reproductor_controller",
    "src.app.controllers.playlist_controller",
]


def generar():
    """Escribe un .html por módulo y un index.html con los enlaces."""
    sys.path.insert(0, RAIZ)
    os.makedirs(CARPETA, exist_ok=True)
    os.chdir(CARPETA)
    for modulo in MODULOS:
        pydoc.writedoc(modulo)
        nombre_html = modulo + ".html"
        with open(nombre_html, encoding="utf-8") as archivo:
            contenido = archivo.read()
        contenido = contenido.replace("file:" + RAIZ, "../..").replace(RAIZ, ".")
        with open(nombre_html, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)

    enlaces = ""
    for modulo in MODULOS:
        enlaces += f'<li><a href="{modulo}.html">{modulo}</a></li>\n'
    with open("index.html", "w", encoding="utf-8") as archivo:
        archivo.write("<!DOCTYPE html>\n<html lang='es'>\n<head><meta charset='utf-8'>"
                      "<title>Documentación del reproductor</title></head>\n<body>\n"
                      "<h1>Documentación del reproductor de música</h1>\n"
                      f"<ul>\n{enlaces}</ul>\n</body>\n</html>\n")


if __name__ == "__main__":
    generar()
