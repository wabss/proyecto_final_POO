import Cancion from "models/cancion.py";
import Playlist from "models/playlist.py";
import FabricaModos from "./fabrica_modos.js";
import ModoReproduccion from "./modo_reproduccion.js";

const CLAVE_PLAYLISTS = "playlists";

export class Reproductor {
    /**
     * Clase del reproductor de la aplicación.
     */
    static _instancia = null;

    #canciones;
    #playlists;

    static obtener(datos) {
        if (Reproductor._instancia === null) {
            Reproductor._instancia = new Reproductor(datos);
        }
        return Reproductor._instancia;
    }

    constructor(datos) {
        if (Reproductor._instancia !== null) {
            throw new Error("Ya existe un reproductor. Use Reproductor.obtener().");
        }
        this._cola = [];
        this._indice = 0;
        this._modo = FabricaModos.crear("normal");
        this.#canciones = new Map();
        this.#playlists = new Map();
        for (const fila of datos.canciones) {
            const cancion = new Cancion(fila.id, fila.titulo, fila.artista, fila.archivo);
            this.#canciones.set(cancion.id, cancion);
        }
        const guardadas = localStorage.getItem(CLAVE_PLAYLISTS);
        const filasPlaylists = guardadas !== null ? JSON.parse(guardadas) : datos.playlists;
        for (const fila of filasPlaylists) {
            const playlist = new Playlist(fila.id, fila.nombre);
            for (const idCancion of fila.canciones) {
                playlist.agregar(this.#canciones.get(idCancion));
            }
            this.#playlists.set(playlist.id, playlist);
        }
        Reproductor._instancia = this;
    }

    canciones() {
        return Array.from(this.#canciones.values());
    }

    playlists() {
        return Array.from(this.#playlists.values());
    }

    get actual() {
        return this._cola.length > 0 ? this._cola[this._indice] : null;
    }

    get modo() {
        return this._modo;
    }

    set modo(valor) {
        if (!(valor instanceof ModoReproduccion)) {
            throw new Error("El modo debe ser un modo de reproducción.");
        }
        this._modo = valor;
    }
    
    crearPlaylist(nombre) {
        const idsExistentes = Array.from(this.#playlists.keys());
        let nuevoId;
        if (idsExistentes.length > 0) {
            nuevoId = Math.max(...idsExistentes) + 1;
        } else {
            nuevoId = 1;
        }
        const playlist = new Playlist(nuevoId, nombre);
        this.#playlists.set(playlist.id, playlist);
        this._guardar();
        return playlist;
    }
    
    agregarAPlaylist(idPlaylist, idCancion) {
        if (!this.#playlists.has(idPlaylist) || !this.#canciones.has(idCancion)) {
            throw new Error("Esa playlist o esa canción no existe.");
        }
        this.#playlists.get(idPlaylist).agregar(this.#canciones.get(idCancion));
        this._guardar();
    }
    
    reproducir(idCancion, idPlaylist = null) {
        let cola;
        if (idPlaylist === null) {
            cola = this.canciones();
        } else if (this.#playlists.has(idPlaylist)) {
            cola = this.#playlists.get(idPlaylist).canciones();
        } else {
            throw new Error("Esa playlist no existe.");
        }
        const ids = [];
        for (const cancion of cola) {
            ids.push(cancion.id);
        }
        if (!ids.includes(idCancion)) {
            throw new Error("Esa canción no está en la lista que se quiere reproducir.");
        }
        this._cola = cola;
        this._indice = ids.indexOf(idCancion);
    }
    
    siguiente() {
        if (this._cola.length === 0) {
            throw new Error("Primero elige una canción para escuchar.");
        }
        const posicionActual = this._indice;
        const total = this._cola.length;
        const modo = this._modo;
        const nuevaPosicion = modo.siguienteIndice(posicionActual, total);
        this._indice = nuevaPosicion;
    }
    
    cambiarModo(nombre) {
        this.modo = FabricaModos.crear(nombre.toLowerCase());
    }
    
    _guardar() {
        const datos = [];
        for (const playlist of this.#playlists.values()) {
            const idsCanciones = [];
            for (const cancion of playlist.canciones()) {
                idsCanciones.push(cancion.id);
            }
            const ficha = {
                id: playlist.id,
                nombre: playlist.nombre,
                canciones: idsCanciones,
            };
            datos.push(ficha);
        }
        localStorage.setItem(CLAVE_PLAYLISTS, JSON.stringify(datos));
    }
}