# Importar el elemento nodo
from s02t0201_linked_list import Node

# Definicion de stack
class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0
        
    # Verificar si el stack esta vacio
    def is_empty(self):
        return self.size == 0

    # Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Pop
    def pop(self):
        # Si esta vacio el stack
        if self.is_empty():
            return None
        # Se toma la refetencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Peek
    # La operacion peak permite inspeccionar el elemento del 
    # top sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    # Rertorna el tamaño de la pila
    def get_size(self):
        return self.size

    # Imprima el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print("Stack values:", stack_values)

# Crear una funcion principal
def main():
    book_stack = Stack()
    # Agregar
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las Fibras")
    book_stack.push("Pequeño Cerdo Capitalista")
    book_stack.push("Money Coach")
    book_stack.push("Padre Rico, Padre Pobre")

    # Orden para leer libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los siguientes libros en este orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())


if __name__ == "__main__":
    main()

    