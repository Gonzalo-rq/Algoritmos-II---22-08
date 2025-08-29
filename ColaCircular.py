class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cola = [None] * capacidad
        self.frente = -1
        self.final = -1

    def esta_llena(self):
        return (self.final + 1) % self.capacidad == self.frente

    def esta_vacia(self):
        return self.frente == -1

    def encolar(self, elemento):
        if self.esta_llena():
            print("La cola está llena. No se puede encolar.")
            return

        if self.esta_vacia():
            self.frente = 0

        self.final = (self.final + 1) % self.capacidad
        self.cola[self.final] = elemento
        print(f"Encolado: {elemento}")

    def desencolar(self):
        if self.esta_vacia():
            print("La cola está vacía. No se puede desencolar.")
            return None

        elemento = self.cola[self.frente]

        if self.frente == self.final:
            # Solo había un elemento
            self.frente = -1
            self.final = -1
        else:
            self.frente = (self.frente + 1) % self.capacidad

        print(f"Desencolado: {elemento}")
        return elemento

    def mostrar(self):
        if self.esta_vacia():
            print("La cola está vacía.")
            return

        print("Contenido de la cola:")
        i = self.frente
        while True:
            print(self.cola[i], end=" ")
            if i == self.final:
                break
            i = (i + 1) % self.capacidad
        print()

cola = ColaCircular(5)

cola.encolar(10)
cola.encolar(20)
cola.encolar(30)
cola.mostrar()

cola.desencolar()
cola.mostrar()

cola.encolar(40)
cola.encolar(50)
cola.encolar(60)  # Debería llenar la cola
cola.mostrar()

cola.encolar(70)  # No debería encolar (cola llena)
