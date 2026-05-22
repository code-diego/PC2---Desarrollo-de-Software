/**
 * Patrón Builder: construye paso a paso un objeto de filtros para la
 * consulta de horarios en la Grilla, evitando el antipatrón de construir
 * el objeto ad-hoc disperso en el componente.
 */
class FiltroGrillaBuilder {
  constructor() {
    this._filtro = {};
  }

  conFecha(fecha) {
    if (fecha) this._filtro.fecha = fecha;
    return this;
  }

  conRuta(rutaId) {
    if (rutaId) this._filtro.ruta_id = rutaId;
    return this;
  }

  build() {
    return { ...this._filtro };
  }
}

export default FiltroGrillaBuilder;
