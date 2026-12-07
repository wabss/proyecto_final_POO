import os
from flask import Flask, render_template, session

from src.app.controllers.inicio_controller import inicio_bp
from src.app.controllers.playlist_controller import playlist_bp
from src.app.controllers.reproductor_controller import reproductor_bp
#from src.app.controllers.user_controller import user_bp
#from src.app.controllers.product_controller import product_bp

# Configurar las rutas de templates y static
template_dir = os.path.join(
    os.path.dirname(__file__), 'src', 'app', 'views', 'templates'
)
static_dir = os.path.join(os.path.dirname(__file__), 'src', 'app', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.secret_key = 'tu_clave_secreta_aqui_cambiar_en_produccion'

# Registrar blueprints de los controladores
app.register_blueprint(inicio_bp)
app.register_blueprint(playlist_bp)
app.register_blueprint(reproductor_bp)
#app.register_blueprint(user_bp)
#app.register_blueprint(product_bp)

@app.route("/")
def index():
    """idk"""
    nombre = session.get('user_name', 'Invitado')
    return render_template("index.html", nombre=nombre)

@app.route("/musica")
def musica():
    """idk"""
    nombre = session.get('user_name', 'Invitado')
    canciones = {
        "1": {
            "titulo": "California",
            "autor": "Los Vangues",
            "archivo": "Los Vaguens - California.mp3"
        },
        "2": {
            "titulo": "Nose",
            "autor": "tampoco se jsjsjsjs",
            "archivo": "mortadelo.mp3"
        },
    } #Falta conectarlo a la base de datos de la musica
    return render_template("musica.html", nombre=nombre, canciones=canciones)

@app.route("/usuario")
def usuario():
    """idk"""
    nombre = session.get('user_name', 'Invitado')
    return render_template("usuario.html", nombre=nombre)

if __name__ == "__main__":
    app.run(debug=True)
