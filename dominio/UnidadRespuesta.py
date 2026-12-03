from .enumeraciones import CondicionServicio, TipoMision, Competencia, CategoriaEquipo, EstadoOperativo, CategoriaVehiculo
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

        if vehiculo.unidad is not None:
            raise OperacionUnidadInvalida(
                "El vehículo ya pertenece a otra unidad"
            )

        for persona in personal:
            if persona.unidad is not None:
                raise OperacionUnidadInvalida(
                    "Una persona ya pertenece a otra unidad"
                )

        for equipo in equipos:
            if equipo.unidad is not None:
                raise OperacionUnidadInvalida(
                    "Un equipo ya pertenece a otra unidad"
                )

        self._identificador = self._generar_identificador()
        self._base_operativa = base_operativa
        self._jefe = jefe
        self._vehiculo = vehiculo
        self._personal = list(personal)
        self._equipos = list(equipos)
        self._condicion_servicio = CondicionServicio.OPERATIVA
        self._mision_actual = None

        for persona in self._personal:
            persona.vincular_unidad(self)

        self._vehiculo.vincular_unidad(self)

        for equipo in self._equipos:
            equipo.vincular_unidad(self)

        self._base_operativa.agregar_unidad(self)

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

    def agregar_personal(self, persona):
        self._exigir_libre()

        persona.vincular_unidad(self)
        self._personal.append(persona)

    def retirar_personal(self, persona):
        self._exigir_libre()

        if persona not in self._personal:
            raise OperacionUnidadInvalida(
                "La persona no pertenece a esta unidad"
            )

        if persona is self._jefe:
            raise OperacionUnidadInvalida(
                "No se puede retirar al jefe de la unidad"
            )

        persona.desvincular_unidad()
        self._personal.remove(persona)

    def cambiar_vehiculo(self, nuevo_vehiculo):
        self._exigir_libre()

        if nuevo_vehiculo is None:
            raise OperacionUnidadInvalida(
                "Debe indicar un vehículo"
            )

        nuevo_vehiculo.vincular_unidad(self)

        self._vehiculo.desvincular_unidad()
        self._vehiculo = nuevo_vehiculo

    def agregar_equipo(self, equipo):
        self._exigir_libre()

        equipo.vincular_unidad(self)
        self._equipos.append(equipo)

    def retirar_equipo(self, equipo):
        self._exigir_libre()

        if equipo not in self._equipos:
            raise OperacionUnidadInvalida(
                "El equipo no pertenece a esta unidad"
            )

        equipo.desvincular_unidad()
        self._equipos.remove(equipo)

    def comprometer(self, mision):
        if mision is None:
            raise OperacionUnidadInvalida(
                "Debe indicar una misión"
            )

        if not self.puede_realizar(mision):
            raise OperacionUnidadInvalida(
                "La unidad no está disponible o no cumple los requisitos de la misión"
            )

        self._mision_actual = mision

    def liberar(self, mision):
        if self._mision_actual is None:
            raise OperacionUnidadInvalida(
                "La unidad no está comprometida"
            )

        if self._mision_actual is not mision:
            raise OperacionUnidadInvalida(
                "La unidad está comprometida en otra misión"
            )

        self._mision_actual = None

    def _cumple_dotacion(self, competencia_adicional, cantidad):

        for conductor in self._personal:

            if conductor.tiene_competencia(Competencia.CONDUCCION):

                cantidad_personal = 0

                for persona in self._personal:

                    if persona is not conductor:
                        if persona.tiene_competencia(competencia_adicional):
                            cantidad_personal += 1

                if cantidad_personal >= cantidad:
                    return True

        return False

    def _tiene_equipo_operativo(self, categoria):

        for equipo in self._equipos:

            if equipo.categoria == categoria:
                if equipo.estado_operativo == EstadoOperativo.OPERATIVO:
                    return True

        return False

    def _cumple_evacuacion(self, cantidad_evacuados):

        return (
                self._vehiculo.categoria == CategoriaVehiculo.TRANSPORTE_PERSONAS
                and self._vehiculo.capacidad_evacuados >= cantidad_evacuados
                and self._cumple_dotacion(Competencia.EVACUACION, 1)
        )

    def _cumple_rescate(self):

        return (
                self._vehiculo.categoria == CategoriaVehiculo.RESCATE
                and self._cumple_dotacion(Competencia.RESCATE, 2)
                and self._tiene_equipo_operativo(CategoriaEquipo.RESCATE)
        )

    def _cumple_asistencia_sanitaria(self):

        return (
                self._vehiculo.categoria == CategoriaVehiculo.AMBULANCIA
                and self._cumple_dotacion(Competencia.PRIMEROS_AUXILIOS, 1)
                and self._tiene_equipo_operativo(CategoriaEquipo.SANITARIO)
        )

    def puede_realizar(self, mision):

        if not self.disponible:
            return False

        if self._vehiculo.estado_operativo != EstadoOperativo.OPERATIVO:
            return False

        if mision.tipo_mision == TipoMision.EVACUACION:
            return self._cumple_evacuacion(mision.cantidad_evacuados)

        if mision.tipo_mision == TipoMision.RESCATE:
            return self._cumple_rescate()

        if mision.tipo_mision == TipoMision.ASISTENCIA_SANITARIA:
            return self._cumple_asistencia_sanitaria()

        return False
