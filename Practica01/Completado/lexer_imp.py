"""Plantilla de la Práctica 1: lexer manual para IMP.

Restricción: no utilizar Lark ni expresiones regulares.
Completa únicamente las secciones marcadas con TODO.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Token:
    """Crea automaticamente una clase para almacenar datos tal
    que despues de construir cada objeto sus atributos sean inmutables."""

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
    """Indica que el lexer encontro un caracter no admitido por IMP."""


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
    # TODO 1: un identificador solo puede EMPEZAR con letra o "_",
    # nunca con un numero (por eso aqui no se checa isdigit).
    return caracter.isalpha() or caracter == "_"


def es_parte_identificador(caracter: str) -> bool:
    """Devuelve True para una letra, digito o guion bajo."""
    # TODO 2: una vez que el identificador ya empezo, si puede seguir
    # con numeros ademas de letras y "_" (ej: "dato_1", "valor2").
    return caracter.isalpha() or caracter.isdigit() or caracter == "_"


def lexer(codigo: str) -> list[Token]:
    """Convierte el codigo fuente de IMP en una lista de tokens."""
    tokens: list[Token] = []
    i = 0
    linea = 1
    columna = 1

    # el ciclo revisa un caracter a la vez con el cursor i.
    # cada rama del if consume lo que le toca y hace continue
    # para que no caiga en las otras ramas ni en el error de abajo.
    while i < len(codigo):
        caracter = codigo[i]

        # TODO 3: espacios y tabs no generan token, solo se saltan.
        if caracter == " " or caracter == "\t":
            i += 1
            columna += 1
            continue

        # TODO 4: salto de linea. aqui la columna se reinicia a 1
        # porque empieza una linea nueva, y linea sube de 1.
        if caracter == "\n":
            i += 1
            linea += 1
            columna = 1
            continue

        # TODO 5: identificador completo (lexema mas largo).
        # primero guardo donde empieza (inicio, linea_inicio, columna_inicio)
        # porque el token debe reportar el INICIO del lexema, no donde
        # termina el cursor despues de moverse.
        if es_inicio_identificador(caracter):
            inicio = i
            linea_inicio = linea
            columna_inicio = columna
            # este while interno es el que evita cortar el identificador
            # a la mitad, avanza mientras el siguiente caracter siga
            # perteneciendo al identificador (letras, numeros, "_")
            while i < len(codigo) and es_parte_identificador(codigo[i]):
                i += 1
                columna += 1
            lexema = codigo[inicio:i]
            tokens.append(Token("ID", lexema, linea_inicio, columna_inicio))
            continue

        # TODO 6: numero completo, misma logica que el identificador
        # pero solo con digitos.
        if caracter.isdigit():
            inicio = i
            linea_inicio = linea
            columna_inicio = columna
            while i < len(codigo) and codigo[i].isdigit():
                i += 1
                columna += 1
            lexema = codigo[inicio:i]
            tokens.append(Token("NUM", lexema, linea_inicio, columna_inicio))
            continue

        # TODO 7: simbolos de un solo caracter. en vez de hacer un if
        # por cada operador, se usa el diccionario SIMBOLOS de la
        # plantilla para no repetir tanto codigo.
        if caracter in SIMBOLOS:
            tokens.append(Token(SIMBOLOS[caracter], caracter, linea, columna))
            i += 1
            columna += 1
            continue

        # TODO 8: si no entro a ninguna rama de arriba, el caracter no
        # pertenece a IMP, entonces se avienta el error con su ubicacion
        # exacta. no se avanza el cursor, se corta la ejecucion aqui.
        raise ErrorLexico(
            f"Caracter no valido {caracter!r} en linea {linea}, columna {columna}"
        )

    return tokens


if __name__ == "__main__":
    fuente = """base = 5;
resultado = base * 4 + 6;
final = resultado * 1;
"""

    for token in lexer(fuente):
        print(token)
