class Lista:
    
    def __init__(self, capacidad=5):
        self.lista = []
        self.capacidad = capacidad

    def agregar(self, elemento):
        if not self.esta_llena():
            self.lista.append(elemento)
        else:
            print("La lista está llena")

    def esta_vacia(self):
        return len(self.lista) == 0

    def esta_llena(self):
        return len(self.lista) >= self.capacidad

    def mostrar(self):
        for elemento in self.lista:
            print(elemento)


# programa principal
mi_lista = Lista()

mi_lista.agregar(10)
mi_lista.agregar(20)
mi_lista.agregar(30)

print("Lista vacía:", mi_lista.esta_vacia())
print("Elementos:")
mi_lista.mostrar()