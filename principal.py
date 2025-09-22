import tkinter as tk
from EstadosAjedrez import EstadoAjedrez
from MotorAjedrez import MotorAjedrez

class AjedrezGUI:
    def __init__(self, root, dificultad):
        self.juego = EstadoAjedrez()
        self.motor = MotorAjedrez()
        self.root = root
        self.dificultad = dificultad
        self.pos_inicial_seleccionada = None
        self.botones = [[None for _ in range(8)] for _ in range(8)]
        
        self.crear_interfaz_tablero()
        self.etiqueta_estado = tk.Label(root, text="Turno del Humano (Blancas)")
        self.etiqueta_estado.pack()
    
    def crear_interfaz_tablero(self):
        self.frame_tablero = tk.Frame(self.root)
        self.frame_tablero.pack()

        for r in range(8):
            for c in range(8):
                color = "white" if (r + c) % 2 == 0 else "gray"
                boton = tk.Button(self.frame_tablero, width=4, height=2, bg=color,
                                  command=lambda row=r, col=c: self.manejar_clic(row, col))
                self.botones[r][c] = boton
                boton.grid(row=r, column=c)

        self.actualizar_interfaz_tablero()

    def actualizar_interfaz_tablero(self):
        for r in range(8):
            for c in range(8):
                pieza = self.juego.tablero[r][c]
                texto = repr(pieza) if pieza else ""
                self.botones[r][c].config(text=texto)
    
    def manejar_clic(self, row, col):
        if self.juego.juego_terminado:
            return

        if self.pos_inicial_seleccionada is None:
            pieza = self.juego.tablero[row][col]
            if pieza and pieza.color == self.juego.turno:
                self.pos_inicial_seleccionada = (row, col)
                print(f"Pieza seleccionada en ({row}, {col})")
        else:
            pos_final = (row, col)
            movimiento = (self.pos_inicial_seleccionada, pos_final)
            movimientos_validos = self.juego.obtener_movimientos_validos()

            if movimiento in movimientos_validos:
                self.juego.realizar_movimiento(self.pos_inicial_seleccionada, pos_final)
                self.actualizar_interfaz_tablero()
                self.pos_inicial_seleccionada = None
                
                self.movimiento_maquina()
            else:
                print("Movimiento inválido. Intente de nuevo.")
                self.pos_inicial_seleccionada = None

    def movimiento_maquina(self):
        if self.juego.juego_terminado or self.juego.turno == "blanco":
            return

        print("La máquina está pensando...")
        mejor_movimiento = self.motor.obtener_mejor_movimiento(self.juego, self.dificultad)
        if mejor_movimiento:
            self.juego.realizar_movimiento(mejor_movimiento[0], mejor_movimiento[1])
            self.actualizar_interfaz_tablero()
            self.etiqueta_estado.config(text="Turno del Humano (Blancas)")
        
        if self.juego.juego_terminado:
            self.etiqueta_estado.config(text=f"¡El juego ha terminado! Ganador: {self.juego.ganador}")
            
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Juego de Ajedrez Humano - Máquina")
    
    frame_dificultad = tk.Frame(root)
    frame_dificultad.pack()
    
    tk.Label(frame_dificultad, text="Selecciona la dificultad").pack()
    
    def iniciar_juego(dificultad):
        frame_dificultad.destroy()
        AjedrezGUI(root, dificultad)

    tk.Button(frame_dificultad, text="Principiante", command=lambda: iniciar_juego("Principiante")).pack()
    tk.Button(frame_dificultad, text="Normal", command=lambda: iniciar_juego("Normal")).pack()
    tk.Button(frame_dificultad, text="Experto", command=lambda: iniciar_juego("Experto")).pack()

    root.mainloop()