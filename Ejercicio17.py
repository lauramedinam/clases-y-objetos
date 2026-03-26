import math

class Punto:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distancia(self, otro):
        return math.sqrt((otro.x-self.x)**2 + (otro.y-self.y)**2)


class Circulo(Punto):

    def __init__(self, x, y, radio):
        super().__init__(x,y)
        self.radio = radio


p1 = Punto(1,2)
p2 = Punto(4,6)

print("Distancia:", p1.distancia(p2))