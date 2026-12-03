
from datetime import datetime

from .enumeraciones import EstadoMision, PrioridadMision, TipoMision
from .excepciones import OperacionMisionInvalida


class Mision:
    def __init__(self, descripcion, prioridad, fecha_creacion,
                 tipo_mision, cantidad_evacuados=None):

        if not descripcion or not descripcion.strip():
            raise OperacionMisionInvalida(
                "La descripción no puede estar vacía"
            )

        if type(fecha_creacion) is not datetime:
            raise OperacionMisionInvalida(
                "La fecha de creación no es válida"
            )

        if tipo_mision not in list(TipoMision):
            raise OperacionMisionInvalida(
                "El tipo de misión no es válido"
            )

        if tipo_mision == TipoMision.EVACUACION:
            if type(cantidad_evacuados) is not int or cantidad_evacuados <= 0:
                raise OperacionMisionInvalida(
                    "La cantidad de evacuados debe ser un entero positivo"
                )

        elif cantidad_evacuados is not None:
            raise OperacionMisionInvalida(
                "Solo las misiones de evacuación requieren cantidad de evacuados"
            )

        self._descripcion = descripcion
        self._prioridad = prioridad
        self._fecha_creacion = fecha_creacion
        self._tipo_mision = tipo_mision
        self._cantidad_evacuados = cantidad_evacuados
        self._estado = EstadoMision.PENDIENTE_ASIGNACION
        self._unidad_asignada = None
        self._novedades = []
        self._historial_asignaciones = []

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def prioridad(self):
        return self._prioridad

    @property
    def fecha_creacion(self):
        return self._fecha_creacion

    @property
    def estado(self):
        return self._estado

    @property
    def unidad_asignada(self):
        return self._unidad_asignada

    @property
    def novedades(self):
        return tuple(self._novedades)

    @property
    def historial_asignaciones(self):
        return tuple(self._historial_asignaciones)

    @property
    def tipo_mision(self):
        return self._tipo_mision

    @property
    def cantidad_evacuados(self):
        return self._cantidad_evacuados

    def asignar_unidad(self, unidad):
        if self._estado != EstadoMision.PENDIENTE_ASIGNACION:
            raise OperacionMisionInvalida(
                "La misión no está pendiente de asignación"
            )

        if unidad is None:
            raise OperacionMisionInvalida(
                "Debe indicar una unidad"
            )

        unidad.comprometer(self)

        self._unidad_asignada = unidad
        self._estado = EstadoMision.ASIGNADA

    def reasignar_unidad(self, nueva_unidad):
        if self._estado != EstadoMision.ASIGNADA:
            raise OperacionMisionInvalida(
                "La misión no puede reasignarse"
            )

        if nueva_unidad is None:
            raise OperacionMisionInvalida(
                "Debe indicar una unidad"
            )

        if nueva_unidad is self._unidad_asignada:
            raise OperacionMisionInvalida(
                "La unidad ya está asignada"
            )

        nueva_unidad.comprometer(self)

        self._unidad_asignada.liberar(self)
        self._unidad_asignada = nueva_unidad

    def rechazar(self):
        if self._estado != EstadoMision.ASIGNADA:
            raise OperacionMisionInvalida(
                "Solo se puede rechazar una misión asignada"
            )

        self._unidad_asignada.liberar(self)
        self._unidad_asignada = None
        self._estado = EstadoMision.PENDIENTE_ASIGNACION

    def iniciar(self):
        if self._estado != EstadoMision.ASIGNADA:
            raise OperacionMisionInvalida(
                "La misión debe estar asignada para iniciarse"
            )

        self._estado = EstadoMision.EN_CURSO

    def finalizar(self):
        if self._estado != EstadoMision.EN_CURSO:
            raise OperacionMisionInvalida(
                "Solo se puede finalizar una misión en curso"
            )

        self._unidad_asignada.liberar(self)
        self._estado = EstadoMision.FINALIZADA

    def cancelar(self):
        if self._estado not in (
                EstadoMision.PENDIENTE_ASIGNACION,
                EstadoMision.ASIGNADA
        ):
            raise OperacionMisionInvalida(
                "La misión no puede cancelarse en su estado actual"
            )

        if self._unidad_asignada is not None:
            self._unidad_asignada.liberar(self)
            self._unidad_asignada = None

        self._estado = EstadoMision.CANCELADA
