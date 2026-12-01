"""Practica 1: pruebas del lexer manual de IMP."""

from lexer_imp import lexer, ErrorLexico


def mostrar_caso(numero: int, descripcion: str, codigo: str) -> None:
    # funcion de apoyo para no repetir el mismo try/except en cada caso.
    # imprime la entrada, corre el lexer y muestra los tokens o el error.
    print(f"Caso {numero}: {descripcion}")
    print(f"Entrada: {codigo!r}")
    try:
        tokens = lexer(codigo)
        if not tokens:
            print("Salida: [] (lista vacia)")
        for token in tokens:
            print(token)
    except ErrorLexico as error:
        print(f"ErrorLexico: {error}")
    print()


def main() -> None:
    # caso 1: no debe importar que no haya espacios entre tokens.
    mostrar_caso(1, "No depender de espacios", "x=25;")

    # caso 2: un numero de varias cifras debe salir como un solo NUM,
    # no como varios digitos sueltos.
    mostrar_caso(2, "Consumir numeros de varias cifras", "total = 125 + 7;")

    # caso 3: un identificador largo debe salir completo, no cortado.
    mostrar_caso(3, "Consumir identificadores completos", "valor2 = dato_1 * 3;")

    # caso 4: probar los 8 simbolos definidos en SIMBOLOS de una vez.
    mostrar_caso(4, "Reconocer todos los simbolos", "r = (a+2)/5;")

    # caso 5: dos lineas para checar que linea sube y columna se
    # reinicia a 1 en cada salto de linea.
    mostrar_caso(
        5,
        "Actualizar linea y columna",
        "x = 1;\ny = 2;\n",
    )

    # caso 6: el "@" no es parte de IMP, debe tronar con ErrorLexico
    # y reportar bien la linea y columna donde aparecio.
    mostrar_caso(6, "Detectar y ubicar caracter invalido", "x = 2 @ 3;")

    # caso 7: entradas vacias o solo con espacios no deben tronar,
    # solo regresar una lista vacia.
    mostrar_caso(7, "Cadena vacia (lista vacia sin fallar)", "")
    mostrar_caso(7, "Cadena solo con espacios (lista vacia sin fallar)", "    \t  ")

    # caso propio 1: identificador que empieza con guion bajo y
    # ademas trae numeros mezclados en dos variables distintas.
    mostrar_caso(
        8,
        "[Propio] Identificador iniciado con guion bajo",
        "_temp = _valor2 + 10;",
    )

    # caso propio 2: parentesis anidados y varios operadores juntos,
    # para checar que no se pierda ningun simbolo en una expresion mas larga.
    mostrar_caso(
        9,
        "[Propio] Parentesis anidados y varios operadores",
        "y = (a + (b - c)) * d / 2;",
    )


if __name__ == "__main__":
    main()
