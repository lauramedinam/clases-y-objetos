class Empleado:
    
    def __init__(self):
        self.nombre = ""
        self.numero = 0

    def leerDatos(self):
        self.nombre = input("Nombre: ")
        self.numero = int(input("Número de empleado: "))

    def verDatos(self):
        print("Nombre:", self.nombre)
        print("Número:", self.numero)


empleados = []

for i in range(3):  # puedes cambiar a 50
    print("\nEmpleado", i+1)
    e = Empleado()
    e.leerDatos()
    empleados.append(e)

print("\nLista de empleados")

for e in empleados:
    e.verDatos()