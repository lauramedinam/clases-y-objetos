class Persona:
    
    def __init__(self, nombre):
        self.nombre = nombre


class Estudiante(Persona):

    def __init__(self, nombre, carrera):
        super().__init__(nombre)
        self.carrera = carrera


class Empleado(Persona):

    def __init__(self, nombre, salario):
        super().__init__(nombre)
        self.salario = salario


class EstudianteEmpleado(Estudiante, Empleado):

    def __init__(self, nombre, carrera, salario):
        Estudiante.__init__(self, nombre, carrera)
        self.salario = salario


personas = [
    Persona("Carlos"),
    Estudiante("Ana", "Software"),
    Empleado("Luis", 2000)
]

personas.sort(key=lambda x: x.nombre)

for p in personas:
    print(p.nombre)