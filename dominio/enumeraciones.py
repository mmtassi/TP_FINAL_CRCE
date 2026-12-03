from enum import Enum


class EstadoAviso(Enum):
    PENDIENTE = "Pendiente"
    ACEPTADO = "Aceptado"
    DESCARTADO = "Descartado"


class TipoSituacion(Enum):
    INUNDACION = "Inundación"
    INCENDIO = "Incendio"
    ACCIDENTE_VIAL = "Accidente vial"


class Gravedad(Enum):
    BAJA = "Baja"
    MEDIA = "Media"
    ALTA = "Alta"

class EstadoEmergencia(Enum):
    ABIERTA = "Abierta"
    CERRADA = "Cerrada"

class EstadoMision(Enum):
    PENDIENTE_ASIGNACION = "Pendiente de asignación"
    ASIGNADA = "Asignada"
    EN_CURSO = "En curso"
    FINALIZADA = "Finalizada"
    CANCELADA = "Cancelada"

class PrioridadMision(Enum):
    BAJA = "Baja"
    MEDIA = "Media"
    ALTA = "Alta"