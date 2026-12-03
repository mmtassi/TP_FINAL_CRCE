
from uuid import uuid4

from .enumeraciones import CategoriaEquipo, EstadoOperativo
from .excepciones import OperacionEquipoInvalida


class Equipo:
    def __init__(self, categoria):

        if categoria not in list(CategoriaEquipo):
            raise OperacionEquipoInvalida(
                "La categoría del equipo no es válida"
            )

        self._identificador = self._generar_identificador()
        self._categoria = categoria
        self._estado_operativo = EstadoOperativo.OPERATIVO
        self._unidad = None

    @property
    def identificador(self):
        return self._identificador

    @property
    def categoria(self):
        return self._categoria

    @property
    def estado_operativo(self):
        return self._estado_operativo

    @property
    def unidad(self):
        return self._unidad

    def cambiar_estado_operativo(self, nuevo_estado):
        if nuevo_estado not in list(EstadoOperativo):
            raise OperacionEquipoInvalida(
                "El estado operativo no es válido"
            )

        if self._unidad is not None and self._unidad.mision_actual is not None:
            raise OperacionEquipoInvalida(
                "No se puede modificar un equipo comprometido en una misión"
            )

        self._estado_operativo = nuevo_estado

    def _generar_identificador(self):
        return f"E-{uuid4().hex[:3].upper()}"

    def vincular_unidad(self, unidad):
        if unidad is None:
            raise OperacionEquipoInvalida(
                "Debe indicar una unidad"
            )

        if self._unidad is not None:
            raise OperacionEquipoInvalida(
                "El equipo ya pertenece a una unidad"
            )

        self._unidad = unidad

    def desvincular_unidad(self):
        if self._unidad is None:
            raise OperacionEquipoInvalida(
                "El equipo no pertenece a ninguna unidad"
            )

        if self._unidad.mision_actual is not None:
            raise OperacionEquipoInvalida(
                "El equipo está comprometido en una misión"
            )

        self._unidad = None
