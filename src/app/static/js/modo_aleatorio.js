/**
 * Clase del modo de reproducción aleatorio.
 */

import ModoReproduccion from "./modoReproduccion.js";

class ModoAleatorio extends ModoReproduccion {

    constructor() {
        super("Aleatorio");
    }

    siguiente_indice(indice_actual, total) {

        if (total <= 1) {
            return indice_actual;
        }

        const indices = Array.from(
            { length: total },
            (_, i) => i
        ).filter(i => i !== indice_actual);

        const posicion = Math.floor(Math.random() * indices.length);

        return indices[posicion];
    }
}

export default ModoAleatorio;