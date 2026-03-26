import math

class Circulo:

    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio**2

    def circunferencia(self):
        return 2 * math.pi * self.radio


class Cilindro(Circulo):

    def __init__(self, radio, altura):
        super().__init__(radio)
        self.altura = altura

    def area(self):
        return 2 * math.pi * self.radio * (self.radio + self.altura)


class CilindroHueco(Cilindro):

    def __init__(self, radio, altura, radio_interno):
        super().__init__(radio, altura)
        self.radio_interno = radio_interno

    def area(self):
        return super().area() - (math.pi * self.radio_interno**2)


c = Circulo(5)
print("Área círculo:", c.area())

cil = Cilindro(5,10)
print("Área cilindro:", cil.area())