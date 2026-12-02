import secrets
import string

class Reportante:
    def __init__(self):
        self._identificador = self._generar_identificador()

    @property
    def identificador(self):
        return self._identificador

    def _generar_identificador(self):
        letras = ''.join(
            secrets.choice(string.ascii_uppercase)
            for _ in range(3)
        )

        numeros = ''.join(
            secrets.choice(string.digits)
            for _ in range(3)
        )

        return f"{letras}-{numeros}"


