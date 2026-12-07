
import ModoReproduccion from "./modo_reproduccion.js";

class ModoNormal extends ModoReproduccion {
    /**
     * Clase del modo de reproducción normal.
     */
    
    constructor() {
        super("Normal");
    }

    siguiente_indice(indiceActual, total) {
        return (indiceActual + 1) % total;
    }
}

export default ModoNormal;