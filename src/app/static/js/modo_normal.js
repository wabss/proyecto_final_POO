/**
 * Clase del modo de reproducción normal.
 */

import ModoReproduccion from "./modoReproduccion.js";

class ModoNormal extends ModoReproduccion {

    constructor() {
        super("Normal");
    }

    siguiente_indice(indice_actual, total) {
        return (indice_actual + 1) % total;
    }
}

export default ModoNormal;