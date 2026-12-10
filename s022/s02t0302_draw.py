import tkinter as tk
from s02t0301_stacks import Stack

class AplicacionDibujo:
    def __init__(self, window):
        self.window = window
        self.window.title("Aplicación de Dibujo")

        self.canvas = tk.Canvas(window, width=700, height=450, bg="white")
        # pack organizal os widgets dentro del contenedor;
        # por defecto, los acomoda de arriba hacia abajo.
        self.canvas.pack(padx=10, pady=10)
        # en el codigo del profe, se importa la clase
       
        # Variaboles para el seguimimiento del dibujo
        self.current_color = "black"
        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None
        self.history = Stack()  # Pila para almacenar el historial de trazos

       
        self.canvas.bind("<ButtonPress-1>", self.start_stroke)
        self.canvas.bind("<B1-Motion>", self.draw_stroke)
        self.canvas.bind("<ButtonRelease-1>", self.end_stroke)

        self.toolbar = tk.Frame(window)
        self.toolbar.pack(pady = 5)

        tk.Button(self.toolbar, text="Deshacer", command=self.undo).pack(side=tk.LEFT, padx=4)

        for color, name in [("black", "Negro"), ("red", "Rojo"), ("green", "Verde"), ("blue", "Azul")]:
            tk.Button(self.toolbar, text=name, command=lambda color=color: self.change_color(color)).pack(side=tk.LEFT, padx=4)

        tk.Button(self.toolbar, text="Limpiar", command=self.clear_canvas).pack(side=tk.LEFT, padx=4)

                 

    def start_stroke(self, event):
        self.current_stroke = []
        self.previous_x = event.x
        self.previous_y = event.y

        radius = 3
        dot = self.canvas.create_oval(
            event.x - radius,
            event.y - radius,
            event.x + radius,
            event.y + radius,
            fill=self.current_color,
            outline=self.current_color,
        )
        self.current_stroke.append(dot)

    def draw_stroke(self, event):
        if self.previous_x is None or self.previous_y is None:
            return

        segment = self.canvas.create_line(
            self.previous_x,
            self.previous_y,
            event.x,
            event.y,
            fill=self.current_color,
            width=6,
            capstyle=tk.ROUND,
        )
        self.current_stroke.append(segment)
        self.previous_x = event.x
        self.previous_y = event.y

    def end_stroke(self, event):
        if self.current_stroke:
            self.history.push(self.current_stroke)

        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None

    def undo(self):
        if self.history.is_empty():
            return

        last_stroke = self.history.pop()
        for item in last_stroke:
            self.canvas.delete(item)

    def change_color(self, color):
        self.current_color = color

    def clear_canvas(self):
        self.canvas.delete("all")
        self.history.clear()  # Limpiar el historial de trazos al limpiar el lienzo
        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None  

if __name__ == "__main__":
    window = tk.Tk()
    app = AplicacionDibujo(window)
    window.mainloop()