class ModoReproduccion {
    /**
     * Clase abstracta para los modos de reproducción.
     */

    constructor(nombre) {
        if (new.target === ModoReproduccion) {
            throw new Error("No se puede instanciar una clase abstracta");
        }
        this._nombre = nombre;
    }

    get nombre() {
        return this._nombre;
    }

    siguiente_indice(indice_actual, total) {
        throw new Error("El método siguiente_indice debe ser implementado");
    }
}

export default ModoReproduccion;