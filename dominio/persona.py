from uuid import uuid4

from .enumeraciones import Competencia
from .excepciones import OperacionPersonaInvalida


class Persona:
    def __init__(self, nombre, competencias):
        if not nombre or not nombre.strip():
            raise OperacionPersonaInvalida(
                "El nombre de la persona no puede estar vacío"
            )

        if not competencias:
            raise OperacionPersonaInvalida(
                "La persona debe tener al menos una competencia"
            )

        if any(competencia not in Competencia for competencia in competencias):
            raise OperacionPersonaInvalida(
                "La persona tiene una competencia inválida"
            )

        if len(competencias) != len(set(competencias)):
            raise OperacionPersonaInvalida(
                "La persona tiene competencias repetidas"
            )

        self._identificador = self._generar_identificador()
        self._nombre = nombre
        self._competencias = list(competencias)
        self._unidad = None

    @property
    def identificador(self):
        return self._identificador

    @property
    def nombre(self):
        return self._nombre

    @property
    def competencias(self):
        return tuple(self._competencias)

    @property
    def unidad(self):
        return self._unidad

    def tiene_competencia(self, competencia):
        return competencia in self._competencias

    def _generar_identificador(self):
        return f"P-{uuid4().hex[:3].upper()}"

    def agregar_competencia(self, competencia):
        if competencia not in Competencia:
            raise OperacionPersonaInvalida("Competencia inválida")

        if competencia in self._competencias:
            raise OperacionPersonaInvalida(
                "La persona ya tiene esa competencia"
            )

        self._competencias.append(competencia)

    def vincular_unidad(self, unidad):
        if unidad is None:
            raise OperacionPersonaInvalida(
                "Debe indicar una unidad"
            )

        if self._unidad is not None:
            raise OperacionPersonaInvalida(
                "La persona ya pertenece a una unidad"
            )

        self._unidad = unidad

    def desvincular_unidad(self):
        if self._unidad is None:
            raise OperacionPersonaInvalida(
                "La persona no pertenece a ninguna unidad"
            )

        if self._unidad.mision_actual is not None:
            raise OperacionPersonaInvalida(
                "La persona está comprometida en una misión"
            )

        self._unidad = None