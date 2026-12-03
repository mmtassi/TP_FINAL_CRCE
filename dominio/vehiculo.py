from uuid import uuid4

from .enumeraciones import CategoriaVehiculo, EstadoOperativo
from .excepciones import OperacionVehiculoInvalida


class Vehiculo:
    def __init__(self, categoria, capacidad_evacuados=None):

        if categoria not in list(CategoriaVehiculo):
            raise OperacionVehiculoInvalida(
                "La categoría del vehículo no es válida"
            )

        if categoria == CategoriaVehiculo.TRANSPORTE_PERSONAS:
            if type(capacidad_evacuados) is not int or capacidad_evacuados <= 0:
                raise OperacionVehiculoInvalida(
                    "La capacidad de evacuados debe ser un entero positivo"
                )
        elif capacidad_evacuados is not None:
            raise OperacionVehiculoInvalida(
                "Solo los vehículos de transporte tienen capacidad de evacuados"
            )

        self._identificador = self._generar_identificador()
        self._categoria = categoria
        self._capacidad_evacuados = capacidad_evacuados
        self._estado_operativo = EstadoOperativo.OPERATIVO
        self._unidad = None

    @property
    def identificador(self):
        return self._identificador

    @property
    def categoria(self):
        return self._categoria

    @property
    def capacidad_evacuados(self):
        return self._capacidad_evacuados

    @property
    def estado_operativo(self):
        return self._estado_operativo

    @property
    def unidad(self):
        return self._unidad

    def cambiar_estado_operativo(self, nuevo_estado):
        if nuevo_estado not in list(EstadoOperativo):
            raise OperacionVehiculoInvalida(
                "El estado operativo no es válido"
            )

        if self._unidad is not None and self._unidad.mision_actual is not None:
            raise OperacionVehiculoInvalida(
                "No se puede modificar un vehículo comprometido en una misión"
            )

        self._estado_operativo = nuevo_estado

    def _generar_identificador(self):
        return f"V-{uuid4().hex[:3].upper()}"

    def vincular_unidad(self, unidad):
        if unidad is None:
            raise OperacionVehiculoInvalida(
                "Debe indicar una unidad"
            )

        if self._unidad is not None:
            raise OperacionVehiculoInvalida(
                "El vehículo ya pertenece a una unidad"
            )

        self._unidad = unidad

    def desvincular_unidad(self):
        if self._unidad is None:
            raise OperacionVehiculoInvalida(
                "El vehículo no pertenece a ninguna unidad"
            )

        if self._unidad.mision_actual is not None:
            raise OperacionVehiculoInvalida(
                "El vehículo está comprometido en una misión"
            )

        self._unidad = None
