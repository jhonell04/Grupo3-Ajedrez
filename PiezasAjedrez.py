class Pieza:
    def __init__(self, color, nombre):
        self.color = color
        self.nombre = nombre

    def __repr__(self):
        return f"{self.color[0]}{self.nombre[0]}"

class Peon(Pieza):
    def __init__(self, color):
        super().__init__(color, "Peon")

class Torre(Pieza):
    def __init__(self, color):
        super().__init__(color, "Torre")

class Caballo(Pieza):
    def __init__(self, color):
        super().__init__(color, "Caballo")

class Alfil(Pieza):
    def __init__(self, color):
        super().__init__(color, "Alfil")

class Reina(Pieza):
    def __init__(self, color):
        super().__init__(color, "Reina")

class Rey(Pieza):
    def __init__(self, color):
        super().__init__(color, "Rey")

def crear_tablero_inicial():
    tablero = [[None for _ in range(8)] for _ in range(8)]
    # Colocar piezas blancas
    tablero[7] = [Torre("blanco"), Caballo("blanco"), Alfil("blanco"), Reina("blanco"), Rey("blanco"), Alfil("blanco"), Caballo("blanco"), Torre("blanco")]
    tablero[6] = [Peon("blanco") for _ in range(8)]
    # Colocar piezas negras
    tablero[0] = [Torre("negro"), Caballo("negro"), Alfil("negro"), Reina("negro"), Rey("negro"), Alfil("negro"), Caballo("negro"), Torre("negro")]
    tablero[1] = [Peon("negro") for _ in range(8)]
    return tablero