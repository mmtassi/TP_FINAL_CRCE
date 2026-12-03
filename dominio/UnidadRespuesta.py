from .enumeraciones import CondicionServicio
from .excepciones import OperacionUnidadInvalida

from uuid import uuid4

class UnidadRespuesta:
    def __init__(self, base_operativa, jefe,
                 vehiculo, personal, equipos):

        if base_operativa is None:
            raise OperacionUnidadInvalida(
                "La unidad debe pertenecer a una base operativa"
            )

        if jefe is None:
            raise OperacionUnidadInvalida(
                "La unidad debe tener un jefe responsable"
            )

        if vehiculo is None:
            raise OperacionUnidadInvalida(
                "La unidad debe tener un vehículo"
            )

        if jefe not in personal:
            raise OperacionUnidadInvalida(
                "El jefe debe integrar la dotación de la unidad"
            )

        if len(personal) != len(set(personal)):
            raise OperacionUnidadInvalida(
                "Hay integrantes repetidos en la dotación"
            )

        if len(equipos) != len(set(equipos)):
            raise OperacionUnidadInvalida(
                "Hay equipos repetidos"
            )

        self._identificador = self._generar_identificador()
        self._base_operativa = base_operativa
        self._jefe = jefe
        self._vehiculo = vehiculo
        self._personal = list(personal)
        self._equipos = list(equipos)
        self._condicion_servicio = CondicionServicio.OPERATIVA
        self._mision_actual = None

    @property
    def identificador(self):
        return self._identificador

    @property
    def base_operativa(self):
        return self._base_operativa

    @property
    def jefe(self):
        return self._jefe

    @property
    def vehiculo(self):
        return self._vehiculo

    @property
    def personal(self):
        return tuple(self._personal)

    @property
    def equipos(self):
        return tuple(self._equipos)

    @property
    def condicion_servicio(self):
        return self._condicion_servicio

    @property
    def mision_actual(self):
        return self._mision_actual

    @property
    def disponible(self):
        return (
            self._condicion_servicio == CondicionServicio.OPERATIVA
            and self._mision_actual is None
        )

    def _exigir_libre(self):
        if self._mision_actual is not None:
            raise OperacionUnidadInvalida(
                "La unidad está comprometida en una misión"
            )

    def cambiar_condicion(self, nueva_condicion):
        self._exigir_libre()

        if nueva_condicion not in list(CondicionServicio):
            raise OperacionUnidadInvalida(
                "La condición de servicio no es válida"
            )

        self._condicion_servicio = nueva_condicion

    def _generar_identificador(self):
        return f"U-{uuid4().hex[:3].upper()}"
