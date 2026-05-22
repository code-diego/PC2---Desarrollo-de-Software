from app.models.ruta import Ruta


class RutaPrototipo:
    """
    Patrón Prototype: encapsula una Ruta existente y permite clonarla
    produciendo un diccionario con los mismos atributos estructurales,
    listo para crear una nueva Ruta con distinto código y nombre.
    """

    def __init__(self, ruta: Ruta):
        self._ruta = ruta

    def clonar(self, nuevo_codigo: str, nuevo_nombre: str) -> dict:
        """Devuelve los datos clonados de la ruta original con nuevo código y nombre."""
        return {
            "codigo":         nuevo_codigo,
            "nombre":         nuevo_nombre,
            "tipo":           self._ruta.tipo,
            "hora_inicio":    str(self._ruta.hora_inicio)[:5],
            "hora_fin":       str(self._ruta.hora_fin)[:5],
            "frecuencia_min": self._ruta.frecuencia_min,
        }
