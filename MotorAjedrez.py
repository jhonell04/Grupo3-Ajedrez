import random
from EstadosAjedrez import EstadoAjedrez

class MotorAjedrez:
    def __init__(self):
        pass

    def obtener_mejor_movimiento(self, estado_juego, dificultad):
        movimientos_posibles = estado_juego.obtener_movimientos_validos()
        if not movimientos_posibles:
            return None

        if dificultad == "Principiante":
            return random.choice(movimientos_posibles)

        elif dificultad == "Normal":
            mejor_movimiento = None
            mejor_puntaje = float('-inf')
            for movimiento in movimientos_posibles:
                puntaje = self.evaluar_tablero(estado_juego, movimiento)
                if puntaje > mejor_puntaje:
                    mejor_puntaje = puntaje
                    mejor_movimiento = movimiento
            return mejor_movimiento

        elif dificultad == "Experto":
            mejor_movimiento, _ = self.minimax(estado_juego, profundidad=3, es_maximizador=True)
            return mejor_movimiento

    def evaluar_tablero(self, estado_juego, movimiento=None):
        puntaje = 0
        valores_piezas = {"Peon": 1, "Caballo": 3, "Alfil": 3, "Torre": 5, "Reina": 9, "Rey": 100}

        temp_estado = estado_juego
        if movimiento:
            pass # Lógica para simular movimiento

        for r in range(8):
            for c in range(8):
                pieza = temp_estado.tablero[r][c]
                if pieza:
                    valor = valores_piezas[pieza.nombre]
                    if pieza.color == "blanco":
                        puntaje += valor
                    else:
                        puntaje -= valor
        return puntaje

    def minimax(self, estado_juego, profundidad, es_maximizador):
        if profundidad == 0 or estado_juego.juego_terminado:
            return None, self.evaluar_tablero(estado_juego)

        return None, 0 # Placeholder