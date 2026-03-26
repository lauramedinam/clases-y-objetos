class Rectangulo:
    
    def __init__(self, largo, ancho):
        self.largo = largo
        self.ancho = ancho

    def area(self):
        return self.largo * self.ancho


class Caja(Rectangulo):

    def __init__(self, largo, ancho, profundidad):
        super().__init__(largo, ancho)
        self.profundidad = profundidad

    def volumen(self):
        return self.largo * self.ancho * self.profundidad


c = Caja(2,3,4)
print("Volumen:", c.volumen())