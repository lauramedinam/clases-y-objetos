class Hora:
    
    def __init__(self, h=0, m=0, s=0):
        self.h = h
        self.m = m
        self.s = s

    def avanzar(self):
        self.s += 1

        if self.s == 60:
            self.s = 0
            self.m += 1

        if self.m == 60:
            self.m = 0
            self.h += 1

        if self.h == 24:
            self.h = 0

    def poner_a_cero(self):
        self.h = 0
        self.m = 0
        self.s = 0

    def mostrar(self):
        print(f"{self.h}:{self.m}:{self.s}")


hora = Hora(23,59,58)
hora.mostrar()

hora.avanzar()
hora.avanzar()

hora.mostrar()