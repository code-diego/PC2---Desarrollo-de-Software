from abc import ABC, abstractmethod


class InformeFactory(ABC):
    """
    Patrón Abstract Factory: interfaz común para crear familias de productos
    de informe (resumen y detalle) sin acoplar el cliente a las clases concretas.
    """

    @abstractmethod
    def crear_resumen(self, datos) -> dict:
        """Crea un informe resumido con los campos más relevantes."""
        ...

    @abstractmethod
    def crear_detalle(self, datos) -> dict:
        """Crea un informe completo con todos los campos disponibles."""
        ...


class InformeChoferFactory(InformeFactory):
    """Concrete Factory A: produce informes de Chofer."""

    def crear_resumen(self, chofer) -> dict:
        return {
            "tipo":     "chofer_resumen",
            "id":       chofer.id,
            "nombre":   f"{chofer.nombres} {chofer.apellidos}",
            "dni":      chofer.dni,
            "estado":   chofer.estado,
            "licencia": chofer.tipo_licencia,
        }

    def crear_detalle(self, chofer) -> dict:
        return {
            "tipo":                  "chofer_detalle",
            "id":                    chofer.id,
            "nombre":                f"{chofer.nombres} {chofer.apellidos}",
            "dni":                   chofer.dni,
            "estado":                chofer.estado,
            "licencia":              chofer.tipo_licencia,
            "numero_licencia":       chofer.numero_licencia,
            "fec_vence_licencia":    str(chofer.fec_vence_licencia),
            "fec_vence_certif_prot": str(chofer.fec_vence_certif_prot),
            "anios_experiencia":     chofer.anios_experiencia,
            "telefono":              chofer.telefono,
            "email":                 chofer.email,
        }


class InformeRutaFactory(InformeFactory):
    """Concrete Factory B: produce informes de Ruta."""

    def crear_resumen(self, ruta) -> dict:
        return {
            "tipo":      "ruta_resumen",
            "id":        ruta.id,
            "codigo":    ruta.codigo,
            "nombre":    ruta.nombre,
            "tipo_ruta": ruta.tipo,
            "activa":    ruta.activa,
        }

    def crear_detalle(self, ruta) -> dict:
        return {
            "tipo":           "ruta_detalle",
            "id":             ruta.id,
            "codigo":         ruta.codigo,
            "nombre":         ruta.nombre,
            "tipo_ruta":      ruta.tipo,
            "hora_inicio":    str(ruta.hora_inicio)[:5],
            "hora_fin":       str(ruta.hora_fin)[:5],
            "frecuencia_min": ruta.frecuencia_min,
            "activa":         ruta.activa,
        }
