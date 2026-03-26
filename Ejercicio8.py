import math

class Punto:

    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z

    def negar(self):
        self.x = -self.x
        self.y = -self.y
        self.z = -self.z

    def norma(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def mostrar(self):
        print("(", self.x, ",", self.y, ",", self.z, ")")


p = Punto(2,3,4)
p.mostrar()
print("Distancia al origen:", p.norma())