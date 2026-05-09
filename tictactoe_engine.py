"""
Motor lógico de Tres en Raya con Minimax y Poda Alfa-Beta.
La IA usa 'O' y el jugador humano usa 'X'.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, asdict
from typing import List, Tuple, Dict, Any

LINEAS_GANADORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

ORDEN_OPTIMO = [4, 0, 2, 6, 8, 1, 3, 5, 7]


@dataclass
class Metricas:
    nodos: int = 0
    podas: int = 0
    tiempo_ms: float = 0.0
    modo: str = "Alfa-Beta"

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["tiempo_ms"] = round(self.tiempo_ms, 4)
        return data


def crear_tablero() -> List[str]:
    return [""] * 9


def normalizar_tablero(tablero: List[str]) -> List[str]:
    """Acepta tableros con '', ' ', X u O y los normaliza a '', X, O."""
    limpio = []
    for celda in tablero:
        valor = str(celda).strip().upper()
        limpio.append(valor if valor in ("X", "O") else "")
    return limpio[:9] + [""] * max(0, 9 - len(limpio))


def verificar_ganador(tablero: List[str], jugador: str) -> bool:
    return any(tablero[a] == tablero[b] == tablero[c] == jugador for a, b, c in LINEAS_GANADORAS)


def obtener_linea_ganadora(tablero: List[str], jugador: str) -> List[int]:
    for a, b, c in LINEAS_GANADORAS:
        if tablero[a] == tablero[b] == tablero[c] == jugador:
            return [a, b, c]
    return []


def es_empate(tablero: List[str]) -> bool:
    return all(celda != "" for celda in tablero) and not verificar_ganador(tablero, "X") and not verificar_ganador(tablero, "O")


def movimientos_posibles(tablero: List[str]) -> List[int]:
    libres = [i for i, celda in enumerate(tablero) if celda == ""]
    return [i for i in ORDEN_OPTIMO if i in libres]


def estado_juego(tablero: List[str]) -> Dict[str, Any]:
    if verificar_ganador(tablero, "X"):
        return {"estado": "gano_humano", "mensaje": "Ganó el jugador humano", "linea": obtener_linea_ganadora(tablero, "X")}
    if verificar_ganador(tablero, "O"):
        return {"estado": "gano_ia", "mensaje": "Ganó la IA", "linea": obtener_linea_ganadora(tablero, "O")}
    if es_empate(tablero):
        return {"estado": "empate", "mensaje": "Empate óptimo", "linea": []}
    return {"estado": "jugando", "mensaje": "Partida en curso", "linea": []}


def minimax(tablero: List[str], es_maximizador: bool, alfa: float, beta: float, profundidad: int, usar_poda: bool, metricas: Metricas) -> Tuple[int, int]:
    metricas.nodos += 1

    if verificar_ganador(tablero, "O"):
        return 10 - profundidad, -1
    if verificar_ganador(tablero, "X"):
        return profundidad - 10, -1
    if es_empate(tablero):
        return 0, -1

    mejor_movimiento = -1

    if es_maximizador:
        mejor_puntuacion = -math.inf
        for mov in movimientos_posibles(tablero):
            tablero[mov] = "O"
            puntuacion, _ = minimax(tablero, False, alfa, beta, profundidad + 1, usar_poda, metricas)
            tablero[mov] = ""

            if puntuacion > mejor_puntuacion:
                mejor_puntuacion = puntuacion
                mejor_movimiento = mov

            if usar_poda:
                alfa = max(alfa, mejor_puntuacion)
                if beta <= alfa:
                    metricas.podas += 1
                    break
        return int(mejor_puntuacion), mejor_movimiento

    mejor_puntuacion = math.inf
    for mov in movimientos_posibles(tablero):
        tablero[mov] = "X"
        puntuacion, _ = minimax(tablero, True, alfa, beta, profundidad + 1, usar_poda, metricas)
        tablero[mov] = ""

        if puntuacion < mejor_puntuacion:
            mejor_puntuacion = puntuacion
            mejor_movimiento = mov

        if usar_poda:
            beta = min(beta, mejor_puntuacion)
            if beta <= alfa:
                metricas.podas += 1
                break
    return int(mejor_puntuacion), mejor_movimiento


def calcular_movimiento_ia(tablero: List[str], usar_poda: bool = True) -> Dict[str, Any]:
    tablero = normalizar_tablero(tablero)
    metricas = Metricas(modo="Alfa-Beta" if usar_poda else "Minimax puro")

    estado_actual = estado_juego(tablero)
    if estado_actual["estado"] != "jugando":
        return {
            "movimiento": -1,
            "tablero": tablero,
            "estado": estado_actual,
            "metricas": metricas.to_dict(),
            "puntuacion": 0,
        }

    inicio = time.perf_counter()
    puntuacion, movimiento = minimax(tablero, True, -math.inf, math.inf, 0, usar_poda, metricas)
    metricas.tiempo_ms = (time.perf_counter() - inicio) * 1000

    if movimiento != -1:
        tablero[movimiento] = "O"

    return {
        "movimiento": movimiento,
        "tablero": tablero,
        "estado": estado_juego(tablero),
        "metricas": metricas.to_dict(),
        "puntuacion": puntuacion,
    }


def comparar_algoritmos(tablero: List[str]) -> Dict[str, Any]:
    tablero = normalizar_tablero(tablero)
    resultado_ab = calcular_movimiento_ia(tablero.copy(), usar_poda=True)
    resultado_puro = calcular_movimiento_ia(tablero.copy(), usar_poda=False)

    nodos_ab = resultado_ab["metricas"]["nodos"]
    nodos_puro = resultado_puro["metricas"]["nodos"]
    ahorro = 0
    if nodos_puro > 0:
        ahorro = ((nodos_puro - nodos_ab) / nodos_puro) * 100

    return {
        "alfa_beta": resultado_ab,
        "minimax_puro": resultado_puro,
        "ahorro_porcentaje": round(ahorro, 2),
        "mismo_movimiento": resultado_ab["movimiento"] == resultado_puro["movimiento"],
    }
