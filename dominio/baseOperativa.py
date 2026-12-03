from uuid import uuid4

from .excepciones import OperacionBaseInvalida


class BaseOperativa:
    def __init__(self, ubicacion):

        if not ubicacion or not ubicacion.strip():
            raise OperacionBaseInvalida(
                "La ubicación no puede estar vacía"
            )

        self._identificador = self._generar_identificador()
        self._ubicacion = ubicacion
        self._unidades = []

    @property
    def identificador(self):
        return self._identificador

    @property
    def ubicacion(self):
        return self._ubicacion

    @property
    def unidades(self):
        return tuple(self._unidades)

    def agregar_unidad(self, unidad):

        if unidad.base_operativa is not self:
            raise OperacionBaseInvalida(
                "La unidad no pertenece a esta base operativa"
            )

        if unidad in self._unidades:
            raise OperacionBaseInvalida(
                "La unidad ya está registrada en esta base"
            )

        self._unidades.append(unidad)

    def _generar_identificador(self):
        return f"B-{uuid4().hex[:3].upper()}"
