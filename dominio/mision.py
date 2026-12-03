
from datetime import datetime

from .enumeraciones import EstadoMision, PrioridadMision
from .excepciones import OperacionMisionInvalida


class Mision:
    def __init__(self, descripcion, prioridad, fecha_creacion):
        if not descripcion or not descripcion.strip():
            raise OperacionMisionInvalida(
                "La descripción no puede estar vacía"
            )

        if type(fecha_creacion) is not datetime:
            raise OperacionMisionInvalida(
                "La fecha de creación no es válida"
            )

        if prioridad not in list(PrioridadMision):
            raise OperacionMisionInvalida(
                "La prioridad de la misión no es válida"
            )

        self._descripcion = descripcion
        self._prioridad = prioridad
        self._fecha_creacion = fecha_creacion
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

    def asignar_unidad(self, unidad):
        if self._estado != EstadoMision.PENDIENTE_ASIGNACION:
            raise OperacionMisionInvalida(
                "La misión no está pendiente de asignación"
            )

        if unidad is None:
            raise OperacionMisionInvalida(
                "Debe indicar una Unidad"
            )

        self._unidad_asignada = unidad
        self._estado = EstadoMision.ASIGNADA

    def reasignar_unidad(self, nueva_unidad):
        if self._estado != EstadoMision.ASIGNADA:
            raise OperacionMisionInvalida(
                "La misión no puede reasignarse"
            )

        if nueva_unidad is None:
            raise OperacionMisionInvalida(
                "Debe indicar una Unidad"
            )

        if nueva_unidad is self._unidad_asignada:
            raise OperacionMisionInvalida(
                "La Unidad ya está asignada"
            )

        self._unidad_asignada = nueva_unidad

    def rechazar(self):
        if self._estado != EstadoMision.ASIGNADA:
            raise OperacionMisionInvalida(
                "Solo se puede rechazar una misión asignada"
            )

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

        self._estado = EstadoMision.FINALIZADA

    def cancelar(self):
        if self._estado not in (
            EstadoMision.PENDIENTE_ASIGNACION,
            EstadoMision.ASIGNADA
        ):
            raise OperacionMisionInvalida(
                "La misión no puede cancelarse en su estado actual"
            )

        self._estado = EstadoMision.CANCELADA
        self._unidad_asignada = None
