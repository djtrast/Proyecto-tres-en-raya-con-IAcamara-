"""
Versión consola del Tres en Raya con IA invencible.
Ejecutar desde la carpeta python:
python tictactoe.py
"""

import os
import sys

# Permite importar el motor desde la carpeta superior.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tictactoe_engine import calcular_movimiento_ia, estado_juego


def imprimir(tablero):
    print("\n    1   2   3")
    for f in range(3):
        valores = []
        for c in range(3):
            i = f * 3 + c
            valores.append(tablero[i] if tablero[i] else str(i))
        print(f"{f + 1}   " + " | ".join(valores))
        if f < 2:
            print("   ---+---+---")
    print()


def pedir_movimiento(tablero):
    while True:
        dato = input("Ingresa fila y columna. Ejemplo: 2 3: ").strip().split()
        if len(dato) != 2:
            print("Debes ingresar dos números: fila columna.")
            continue
        try:
            fila, columna = int(dato[0]), int(dato[1])
            if fila not in (1, 2, 3) or columna not in (1, 2, 3):
                print("La fila y columna deben estar entre 1 y 3.")
                continue
            indice = (fila - 1) * 3 + (columna - 1)
            if tablero[indice] != "":
                print("Esa celda ya está ocupada.")
                continue
            return indice
        except ValueError:
            print("Ingresa números válidos.")


def main():
    print("=== Tres en Raya IA ===")
    print("[1] Alfa-Beta recomendado")
    print("[2] Minimax puro comparativo")
    modo = input("Selecciona modo: ").strip()
    usar_poda = modo != "2"

    tablero = [""] * 9
    turno_humano = True

    while True:
        imprimir(tablero)
        estado = estado_juego(tablero)
        if estado["estado"] != "jugando":
            print(estado["mensaje"])
            break

        if turno_humano:
            mov = pedir_movimiento(tablero)
            tablero[mov] = "X"
            turno_humano = False
        else:
            resultado = calcular_movimiento_ia(tablero, usar_poda=usar_poda)
            tablero = resultado["tablero"]
            m = resultado["metricas"]
            print(f"IA juega en celda {resultado['movimiento']} | modo={m['modo']} | nodos={m['nodos']} | podas={m['podas']} | tiempo={m['tiempo_ms']} ms")
            turno_humano = True


if __name__ == "__main__":
    main()
