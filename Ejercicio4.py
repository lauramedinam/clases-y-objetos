class Cadena:
    
    def __init__(self, texto=""):
        self.texto = texto
        self.longitud = len(texto)

    def set_texto(self, texto):
        self.texto = texto
        self.longitud = len(texto)

    def get_texto(self):
        return self.texto

    def caracter(self, i):
        if 0 <= i < self.longitud:
            return self.texto[i]
        else:
            return "Índice fuera de rango"

    def mostrar(self):
        print("Cadena:", self.texto)
        print("Longitud:", self.longitud)


c = Cadena("Python")
c.mostrar()
print("Caracter en posición 2:", c.caracter(2))