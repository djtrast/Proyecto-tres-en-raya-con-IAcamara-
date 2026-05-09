# Tres en Raya IA - Minimax, Poda Alfa-Beta y OpenCV

Proyecto Capstone de Inteligencia Artificial.

## Objetivo
Desarrollar en Python un juego de Tres en Raya matemáticamente invencible usando Minimax optimizado con Poda Alfa-Beta. Además, se integra OpenCV para detectar el rostro del jugador humano y habilitar su turno de forma automática.

## Estructura

```txt
Proy6_capstone/
├── app.py
├── tictactoe_engine.py
├── requirements.txt
├── README.md
├── python/
│   └── tictactoe.py
└── templates/
    └── index.html
```

## Instalación

```bash
cd Proy6_capstone
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución web con OpenCV

```bash
python app.py
```

Abrir en el navegador:

```txt
http://127.0.0.1:5000
```

## Ejecución consola

```bash
cd python
python tictactoe.py
```

## Funcionamiento de OpenCV

La cámara se abre desde el navegador con `getUserMedia`. Cada cierto tiempo se captura un frame y se envía al backend Flask. El backend usa OpenCV y Haar Cascade para detectar rostros.

Si se detecta rostro y es turno humano, el tablero permite seleccionar una celda. Si no hay rostro, el turno humano queda bloqueado.

## Entregables sugeridos

- Código fuente en GitHub.
- README documentado.
- Video demostrativo mostrando:
  1. Inicio del servidor con `python app.py`.
  2. Activación de cámara.
  3. Bloqueo del tablero cuando no hay rostro.
  4. Habilitación del tablero cuando se detecta el rostro.
  5. Partida contra la IA invencible.
  6. Métricas de nodos, podas y comparación entre Minimax puro y Alfa-Beta.
