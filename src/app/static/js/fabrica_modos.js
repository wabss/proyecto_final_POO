import { ModoNormal } from "./modo_normal.js";
import { ModoAleatorio } from "./modo_aleatorio.js";

class FabricaModos {
    /**
     * Clase que representa una fábrica de modos de reproducción.
     */

    static crear(nombre) {
        /**
         * Crea una instancia del modo de reproducción
         * correspondiente al nombre proporcionado.
         */

        if (nombre === "normal") {
            return new ModoNormal();
        } else if (nombre === "aleatorio") {
            return new ModoAleatorio();
        } else {
            throw new Error(`Modo desconocido: ${nombre}`);
        }
    }
}

export { FabricaModos };