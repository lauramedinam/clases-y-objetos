class FiguraGeometrica:
    
    def dibujar(self):
        print("Dibujando figura")

    def mover(self):
        print("Moviendo figura")


class Punto(FiguraGeometrica):
    pass


class Linea(FiguraGeometrica):
    pass


class Rectangulo(FiguraGeometrica):
    pass


class Triangulo(FiguraGeometrica):
    pass


f = Rectangulo()
f.dibujar()