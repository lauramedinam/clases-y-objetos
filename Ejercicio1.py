class Persona:
    
    def __init__(self, nombre="", fecha_nacimiento="", anio_graduacion=0):
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.anio_graduacion = anio_graduacion

    
    def get_nombre(self):
        return self.nombre

    def get_fecha(self):
        return self.fecha_nacimiento

    def get_anio(self):
        return self.anio_graduacion

    
    def set_nombre(self, nombre):
        self.nombre = nombre

    def set_fecha(self, fecha):
        self.fecha_nacimiento = fecha

    def set_anio(self, anio):
        self.anio_graduacion = anio

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Fecha de nacimiento:", self.fecha_nacimiento)
        print("Año de graduación:", self.anio_graduacion)



persona1 = Persona()

persona1.set_nombre(input("Ingrese nombre: "))
persona1.set_fecha(input("Ingrese fecha de nacimiento: "))
persona1.set_anio(int(input("Ingrese año de graduación: ")))

print("\nDatos de la persona")
persona1.mostrar()