"""Plantilla de la Práctica 1: lexer manual para IMP.

Restricción: no utilizar Lark ni expresiones regulares.
Completa únicamente las secciones marcadas con TODO.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
"""Crea automáticamente una clase para almacenar datos tal
   que después de construir cada objeto sus atributos sean inmutables."""
class Token:
    tipo: str
    valor: str
    linea: int
    columna: int

    def __repr__(self) -> str:
        return (
            f"Token({self.tipo!r}, {self.valor!r}, "
            f"linea={self.linea}, columna={self.columna})"
        )


class ErrorLexico(Exception):
    """Indica que el lexer encontró un carácter no admitido por IMP."""


SIMBOLOS = {
    "=": "ASIG",
    "+": "SUMA",
    "-": "RESTA",
    "*": "MULT",
    "/": "DIV",
    "(": "PAR_IZQ",
    ")": "PAR_DER",
    ";": "PYC",
}


def es_inicio_identificador(caracter: str) -> bool:
    """Devuelve True para una letra o guion bajo."""
    # TODO 1
    return caracter.isalpha() or caracter == '_'


def es_parte_identificador(caracter: str) -> bool:
    """Devuelve True para una letra, dígito o guion bajo."""
    # TODO 2
    return caracter.isalpha() or caracter.isdigit() or caracter == '_'


def lexer(codigo: str) -> list[Token]:
    """Convierte el código fuente de IMP en una lista de tokens."""
    tokens: list[Token] = []
    i = 0
    linea = 1
    columna = 1

    while i < len(codigo):
        caracter = codigo[i]

        # TODO 3: omitir espacios y tabuladores actualizando i y columna.
        if codigo[i] == ' ' or codigo[i] == '\t':
            columna+=1
            i+=
            continue
        
        # TODO 4: procesar el salto de línea actualizando i, linea y columna.
        if codigo[i] == '\n':
            i+=
            linea+=1
            columna=1
                        
        # TODO 5: reconocer un identificador completo (lexema más largo).

        # TODO 6: reconocer un número entero completo (lexema más largo).

        # TODO 7: reconocer los símbolos de un carácter definidos en SIMBOLOS.

        # TODO 8: si nada coincide, lanzar ErrorLexico e indicar carácter,
        #         línea y columna.
        raise NotImplementedError("Falta completar el lexer")

    return tokens


if __name__ == "__main__":
    fuente = """base = 5;
resultado = base * 4 + 6;
final = resultado * 1;
"""

    for token in lexer(fuente):
        print(token)

