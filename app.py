"""
Aplicación principal del proyecto Capstone.
Integra:
- Motor lógico de Tres en Raya invencible con Minimax + Poda Alfa-Beta.
- Interfaz web.
- Reconocimiento facial con OpenCV para habilitar el turno humano.
"""

from __future__ import annotations

import base64
from typing import Any, Dict

import cv2
import numpy as np
from flask import Flask, jsonify, render_template, request

from tictactoe_engine import calcular_movimiento_ia, comparar_algoritmos, estado_juego, normalizar_tablero

app = Flask(__name__)

# Clasificador Haar Cascade incluido en OpenCV.
CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)


def decodificar_imagen_base64(data_url: str):
    """Convierte una imagen enviada desde el navegador en un frame OpenCV."""
    if not data_url or "," not in data_url:
        return None

    try:
        encoded = data_url.split(",", 1)[1]
        image_bytes = base64.b64decode(encoded)
        np_arr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        return frame
    except Exception:
        return None


def detectar_rostros(frame) -> Dict[str, Any]:
    """Detecta rostros usando OpenCV y devuelve datos simples para la UI."""
    if frame is None:
        return {"rostro_detectado": False, "cantidad": 0, "rostros": []}

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gris = cv2.equalizeHist(gris)

    rostros = face_cascade.detectMultiScale(
        gris,
        scaleFactor=1.1,
        minNeighbors=6,
        minSize=(80, 80),
        flags=cv2.CASCADE_SCALE_IMAGE,
    )

    rostros_lista = []
    for (x, y, w, h) in rostros:
        rostros_lista.append({"x": int(x), "y": int(y), "w": int(w), "h": int(h)})

    return {
        "rostro_detectado": len(rostros_lista) > 0,
        "cantidad": len(rostros_lista),
        "rostros": rostros_lista,
    }


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/estado")
def api_estado():
    data = request.get_json(force=True, silent=True) or {}
    tablero = normalizar_tablero(data.get("tablero", []))
    return jsonify(estado_juego(tablero))


@app.post("/api/ia")
def api_ia():
    data = request.get_json(force=True, silent=True) or {}
    tablero = normalizar_tablero(data.get("tablero", []))
    usar_poda = bool(data.get("usar_poda", True))
    return jsonify(calcular_movimiento_ia(tablero, usar_poda=usar_poda))


@app.post("/api/comparar")
def api_comparar():
    data = request.get_json(force=True, silent=True) or {}
    tablero = normalizar_tablero(data.get("tablero", []))
    return jsonify(comparar_algoritmos(tablero))


@app.post("/api/detectar-rostro")
def api_detectar_rostro():
    data = request.get_json(force=True, silent=True) or {}
    frame = decodificar_imagen_base64(data.get("imagen", ""))
    resultado = detectar_rostros(frame)
    return jsonify(resultado)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
