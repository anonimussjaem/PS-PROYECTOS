"""Mis pruebas de entrenamiento de la Práctica 2.

Correr desde la carpeta practica02:
    python -m unittest tests.test_mis_pruebas -v
"""

import unittest
from src import asa as a, lexer, parser


def asa(fuente):
    """Texto -> ASA ya desendulzado (lexer + parser)."""
    tokens, tabla = lexer.analiza(fuente)
    return parser.analiza(tokens)


def mostrar(fuente):
    """Imprime el ASA de un programa. Útil para ver qué sale."""
    print(asa(fuente))


class MisPruebas(unittest.TestCase):

    # Ejemplo de cómo se escribe una prueba (ya funciona):
    def test_ejemplo_asignacion(self):
        self.assertEqual(
            asa("X := 12;"),
            a.PROGRAMA([a.ASIG(a.LOC("X"), a.NUM(12))])
        )
    """

    def test_print_sin_parentesis(self):
        self.assertEqual(
            asa("print 5;"),
            a.PROGRAMA([a.PRINT(a.NUM(5))])
        )

    def test_inc_2(self):
        self.assertEqual(
            asa("x++;"),
            a.PROGRAMA([a.ASIG(a.LOC("x"),a.PLUS(a.LOC("x"),a.NUM(2)))])
        )
    
    def test_comentario_gato(self):
        self.assertEqual(
            asa("# hola\nX := 1;"),
            a.PROGRAMA([a.ASIG(a.LOC("X"),a.NUM(1))])
        )
    """
    def test_mayuscula(self):
        self.assertEqual(
            asa("X := true;"),
            a.PROGRAMA([a.ASIG(a.LOC("X"),a.BOOL(True))])
        )
    # ---- Mis pruebas: copia el formato de arriba ----

    # def test_ejercicio_1(self):
    #     self.assertEqual(
    #         asa("..."),
    #         a.PROGRAMA([...])
    #     )


if __name__ == "__main__":
    unittest.main()
