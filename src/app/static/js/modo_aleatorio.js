
import ModoReproduccion from "./modo_reproduccion.js";

class ModoAleatorio extends ModoReproduccion {
    /**
     * Clase del modo de reproducción aleatorio.
     */
    
    constructor() {
        super("Aleatorio");
    }

    siguiente_indice(indiceActual, total) {

        if (total <= 1) {
            return indiceActual;
        }

        const indices = Array.from(
            { length: total },
            (_, i) => i
        ).filter(i => i !== indiceActual);

        const posicion = Math.floor(Math.random() * indices.length);

        return indices[posicion];
    }
}

export default ModoAleatorio;