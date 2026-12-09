# Reproductor de música

Proyecto final de Programación Orientada a Objetos (Universidad Nacional de Colombia, 2026-2).

Es una aplicación web hecha en Python con Flask y organizada en modelo, vista y controlador (MVC).
Se pueden escuchar canciones, pasar a la siguiente en orden o al azar, crear playlists, agregarles
canciones y reproducir desde una playlist. Cuando una canción termina, pasa sola a la siguiente.

## Integrantes

- Diego
- Jesús Afonso
- Juan Hernández
- Juan Daniel Martínez

## Qué hay que instalar

- Python 3.9 o más nuevo.
- Flask, que está en `requirements.txt`.

## Cómo se ejecuta

1. Abrir una terminal en la carpeta del proyecto (la que tiene `run.py`).
2. Crear y activar un entorno virtual:
   - Windows:
     ```
     python -m venv venv
     venv\Scripts\activate
     ```
   - Mac o Linux:
     ```
     python3 -m venv venv
     source venv/bin/activate
     ```
3. Instalar lo necesario:
   ```
   pip install -r requirements.txt
   ```
4. Ejecutar la aplicación:
   ```
   python run.py
   ```
5. Abrir en el navegador: http://127.0.0.1:8000

Para apagarla se usa `Ctrl + C` en la terminal. Si una canción no empieza a sonar sola, se presiona
el botón de play del reproductor (algunos navegadores piden un clic antes de reproducir audio).

## Cómo se usa

- **Reproducir**: cada canción tiene su botón. Arriba aparece la canción que suena.
- **Siguiente**: pasa a la siguiente canción según el modo.
- **Normal / Aleatorio**: en orden o al azar (nunca repite la que está sonando).
- **Playlists**: se crean con un nombre de 1 a 30 letras y se les agregan canciones con la lista
  que tiene cada canción. Si se reproduce desde una playlist, Siguiente se mueve dentro de esa playlist.

Si algo no se puede hacer (por ejemplo una playlist sin nombre o una canción repetida), la página muestra un aviso.

## Estructura (modelo, vista y controlador)

```
run.py                      punto de entrada
src/app/models/             el modelo: las 7 clases
src/app/controllers/        las rutas de Flask (inicio, reproductor y playlists)
src/app/views/templates/    las páginas: base.html e inicio.html
src/app/static/             css/estilos.css, js/reproductor.js y audio/ (2 canciones)
src/app/data/               canciones.json y playlists.json
tests/                      pruebas del modelo
docs/                       diagrama UML y documentación generada
```

## Conceptos de POO en el código

- **Herencia y clase abstracta**: `ModoNormal` y `ModoAleatorio` heredan de `ModoReproduccion`
  (abstracta, con `ABC` y `@abstractmethod`) y sobrescriben `siguiente_indice`.
- **Polimorfismo**: `Reproductor.siguiente()` llama `siguiente_indice()` sin saber qué modo es.
  También `__str__` en `Cancion` y `__len__` en `Playlist`.
- **Encapsulamiento**: atributos con `_` y `__`, y `@property` que validan (título de la canción,
  nombre de la playlist y modo del reproductor).
- **Relaciones**:
  - composición: `Reproductor` con `Cancion` y `Playlist`;
  - agregación: `Playlist` con `Cancion`, y la cola del `Reproductor`;
  - asociación: `Reproductor` con `ModoReproduccion`;
  - dependencia: `Reproductor` usa `FabricaModos`.

## Patrones de diseño

| Patrón | Clases | Dónde se usa desde la página |
|---|---|---|
| Singleton | `Reproductor` (`obtener()`) | Todas las rutas usan `Reproductor.obtener()` |
| Strategy | `ModoReproduccion`, `ModoNormal`, `ModoAleatorio`; `Reproductor` es el contexto | Botón Siguiente y el final de cada canción (`POST /siguiente`) |
| Factory | `FabricaModos` (`crear()`) | Botones Normal y Aleatorio (`POST /modo/<nombre>`) |

## Documentación

- Diagrama de clases: `docs/uml/diagrama_clases.png` y el editable `docs/uml/diagrama_clases.drawio`.
- Documentación web: abrir `docs/pydoc/index.html`. Se vuelve a generar con `python docs/generar_docs.py`.

## Pruebas

Con el entorno virtual activo, desde la carpeta del proyecto:

```
python -m unittest
```

## Datos

Las canciones y las playlists se guardan en `src/app/data/` en archivos JSON.
Las dos canciones («California» y «Mortadelo») vienen del repositorio del grupo y se usan como prueba.
