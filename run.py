"""Punto de entrada de la aplicación. Se ejecuta con: python run.py"""
from flask import Flask

from src.app.controllers.inicio_controller import inicio_bp
from src.app.controllers.playlist_controller import playlist_bp
from src.app.controllers.reproductor_controller import reproductor_bp

app = Flask(__name__, template_folder="src/app/views/templates", static_folder="src/app/static")
app.secret_key = "reproductor-poo-2026"

app.register_blueprint(inicio_bp)
app.register_blueprint(playlist_bp)
app.register_blueprint(reproductor_bp)

if __name__ == "__main__":
    app.run(debug=True, port=8000)
