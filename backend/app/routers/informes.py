from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.routers.auth import obtener_usuario_actual
from app.services import chofer_service, ruta_service
from app.factories.informe_factory import InformeChoferFactory, InformeRutaFactory

router = APIRouter()

# Instancias únicas de cada factory (reutilizadas en cada request)
_chofer_factory = InformeChoferFactory()
_ruta_factory   = InformeRutaFactory()


@router.get("/chofer/{chofer_id}")
def informe_chofer(
    chofer_id: int,
    db: Session = Depends(get_db),
    usuario: dict = Depends(obtener_usuario_actual),
):
    chofer = chofer_service.obtener_chofer(db, chofer_id)
    if not chofer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chofer {chofer_id} no encontrado",
        )
    return {
        "resumen": _chofer_factory.crear_resumen(chofer),
        "detalle": _chofer_factory.crear_detalle(chofer),
    }


@router.get("/ruta/{ruta_id}")
def informe_ruta(
    ruta_id: int,
    db: Session = Depends(get_db),
    usuario: dict = Depends(obtener_usuario_actual),
):
    ruta = ruta_service.obtener_ruta(db, ruta_id)
    if not ruta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ruta {ruta_id} no encontrada",
        )
    return {
        "resumen": _ruta_factory.crear_resumen(ruta),
        "detalle": _ruta_factory.crear_detalle(ruta),
    }
