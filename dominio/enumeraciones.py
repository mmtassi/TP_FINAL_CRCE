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

class CondicionServicio(Enum):
    OPERATIVA = "Operativa"
    MANTENIMIENTO = "Mantenimiento"
    FUERA_DE_SERVICIO = "Fuera de servicio"

class Competencia(Enum):
    CONDUCCION = "Conducción"
    EVACUACION = "Evacuación"
    RESCATE = "Rescate"
    PRIMEROS_AUXILIOS = "Primeros auxilios"

class CategoriaVehiculo(Enum):
    TRANSPORTE_PERSONAS = "Transporte de personas"
    RESCATE = "Vehículo de rescate"
    AMBULANCIA = "Ambulancia"

class EstadoOperativo(Enum):
    OPERATIVO = "Operativo"
    FUERA_DE_SERVICIO = "Fuera de servicio"

class CategoriaEquipo(Enum):
    RESCATE = "Equipo de rescate"
    SANITARIO = "Equipo sanitario"

class TipoMision(Enum):
    EVACUACION = "Evacuación"
    RESCATE = "Rescate"
    ASISTENCIA_SANITARIA = "Asistencia sanitaria"