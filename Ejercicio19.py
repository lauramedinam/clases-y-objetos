class Nombre:
    
    def __init__(self):
        self.nombre = ""
        self.apellido1 = ""
        self.apellido2 = ""

    def leer_nombre(self):
        self.nombre = input("Nombre: ")
        self.apellido1 = input("Primer apellido: ")
        self.apellido2 = input("Segundo apellido: ")

    def mostrar(self):
        print(self.nombre, self.apellido1, self.apellido2)


class Direccion(Nombre):

    def __init__(self):
        super().__init__()
        self.calle = ""
        self.ciudad = ""

    def nueva_direccion(self):
        self.calle = input("Calle: ")
        self.ciudad = input("Ciudad: ")

    def mostrar(self):
        super().mostrar()
        print(self.calle, self.ciudad)


d = Direccion()
d.leer_nombre()
d.nueva_direccion()
d.mostrar()