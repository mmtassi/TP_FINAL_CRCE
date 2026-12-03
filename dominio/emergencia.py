from datetime import datetime

from .aviso import Aviso
from .enumeraciones import EstadoEmergencia, EstadoAviso, Gravedad
from .excepciones import OperacionEmergenciaInvalida


class Emergencia:
    def __init__(self, aviso, gravedad_confirmada, fecha_hora):
        if type(aviso) is not Aviso:
            raise OperacionEmergenciaInvalida("El aviso no es válido")

        if aviso.estado != EstadoAviso.ACEPTADO:
            raise OperacionEmergenciaInvalida("El aviso no está aceptado")

        if gravedad_confirmada not in list(Gravedad):
            raise OperacionEmergenciaInvalida("La gravedad confirmada no es válida")

        if type(fecha_hora) is not datetime:
            raise OperacionEmergenciaInvalida("La fecha y hora no son válidas")

        self._aviso = aviso
        self._gravedad_confirmada = gravedad_confirmada
        self._fecha_hora = fecha_hora
        self._estado_emergencia = EstadoEmergencia.ABIERTA
        self._misiones = []

    @property
    def aviso(self):
        return self._aviso

    @property
    def gravedad_confirmada(self):
        return self._gravedad_confirmada

    @property
    def fecha_hora(self):
        return self._fecha_hora

    @property
    def estado_emergencia(self):
        return self._estado_emergencia

    @property
    def misiones(self):
        return tuple(self._misiones)

    def _exigir_abierta(self):
        if self._estado_emergencia != EstadoEmergencia.ABIERTA:
            raise OperacionEmergenciaInvalida("La emergencia no está abierta")

    def cerrar(self):
        self._exigir_abierta()
        self._estado_emergencia = EstadoEmergencia.CERRADA
