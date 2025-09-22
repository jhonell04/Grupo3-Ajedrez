from PiezasAjedrez import crear_tablero_inicial, Peon, Torre, Caballo, Alfil, Reina, Rey

class EstadoAjedrez:
    def __init__(self):
        self.tablero = crear_tablero_inicial()
        self.turno = "blanco"
        self.juego_terminado = False
        self.ganador = None
        self.historial_movimientos = []
        self.posiciones_al_paso = ()

    def obtener_movimientos_validos(self):
        movimientos_validos = []
        for r in range(8):
            for c in range(8):
                pieza = self.tablero[r][c]
                if pieza and pieza.color == self.turno:
                    if isinstance(pieza, Peon):
                        self.obtener_movimientos_peon(r, c, movimientos_validos)
                    elif isinstance(pieza, Torre):
                        self.obtener_movimientos_lineales(r, c, movimientos_validos, es_torre=True)
                    elif isinstance(pieza, Caballo):
                        self.obtener_movimientos_caballo(r, c, movimientos_validos)
                    elif isinstance(pieza, Alfil):
                        self.obtener_movimientos_lineales(r, c, movimientos_validos, es_alfil=True)
                    elif isinstance(pieza, Reina):
                        self.obtener_movimientos_lineales(r, c, movimientos_validos, es_reina=True)
                    elif isinstance(pieza, Rey):
                        self.obtener_movimientos_rey(r, c, movimientos_validos)
        return movimientos_validos

    def obtener_movimientos_peon(self, r, c, movimientos_validos):
        direccion = -1 if self.turno == "blanco" else 1
        fila_inicio = 6 if self.turno == "blanco" else 1

        # Movimiento de un paso
        if self.es_valido(r + direccion, c) and self.tablero[r + direccion][c] is None:
            movimientos_validos.append(((r, c), (r + direccion, c)))
            # Movimiento de dos pasos (si es la primera vez)
            if r == fila_inicio and self.tablero[r + 2 * direccion][c] is None:
                movimientos_validos.append(((r, c), (r + 2 * direccion, c)))

        # Capturas en diagonal
        if self.es_valido(r + direccion, c + 1) and self.tablero[r + direccion][c + 1] and self.tablero[r + direccion][c + 1].color != self.turno:
            movimientos_validos.append(((r, c), (r + direccion, c + 1)))
        if self.es_valido(r + direccion, c - 1) and self.tablero[r + direccion][c - 1] and self.tablero[r + direccion][c - 1].color != self.turno:
            movimientos_validos.append(((r, c), (r + direccion, c - 1)))

    def obtener_movimientos_lineales(self, r, c, movimientos_validos, es_torre=False, es_alfil=False, es_reina=False):
        direcciones = []
        if es_torre or es_reina:
            direcciones.extend([(0, 1), (0, -1), (1, 0), (-1, 0)])
        if es_alfil or es_reina:
            direcciones.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])

        for dr, dc in direcciones:
            for i in range(1, 8):
                nueva_r, nueva_c = r + dr * i, c + dc * i
                if not self.es_valido(nueva_r, nueva_c):
                    break
                
                pieza_destino = self.tablero[nueva_r][nueva_c]
                if pieza_destino is None:
                    movimientos_validos.append(((r, c), (nueva_r, nueva_c)))
                elif pieza_destino.color != self.turno:
                    movimientos_validos.append(((r, c), (nueva_r, nueva_c)))
                    break
                else:
                    break

    def obtener_movimientos_caballo(self, r, c, movimientos_validos):
        movimientos = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                       (1, -2), (1, 2), (2, -1), (2, 1)]
        for dr, dc in movimientos:
            nueva_r, nueva_c = r + dr, c + dc
            if self.es_valido(nueva_r, nueva_c):
                pieza_destino = self.tablero[nueva_r][nueva_c]
                if pieza_destino is None or pieza_destino.color != self.turno:
                    movimientos_validos.append(((r, c), (nueva_r, nueva_c)))

    def obtener_movimientos_rey(self, r, c, movimientos_validos):
        movimientos = [(-1, -1), (-1, 0), (-1, 1),
                       (0, -1),           (0, 1),
                       (1, -1), (1, 0), (1, 1)]
        for dr, dc in movimientos:
            nueva_r, nueva_c = r + dr, c + dc
            if self.es_valido(nueva_r, nueva_c):
                pieza_destino = self.tablero[nueva_r][nueva_c]
                if pieza_destino is None or pieza_destino.color != self.turno:
                    movimientos_validos.append(((r, c), (nueva_r, nueva_c)))

    def es_valido(self, r, c):
        return 0 <= r < 8 and 0 <= c < 8

    def realizar_movimiento(self, pos_inicio, pos_fin):
        self.tablero[pos_fin[0]][pos_fin[1]] = self.tablero[pos_inicio[0]][pos_inicio[1]]
        self.tablero[pos_inicio[0]][pos_inicio[1]] = None
        self.cambiar_turno()
        self.verificar_juego_terminado()
        
    def cambiar_turno(self):
        self.turno = "negro" if self.turno == "blanco" else "blanco"

    def verificar_juego_terminado(self):
        # Lógica para verificar las condiciones de estado meta
        pass