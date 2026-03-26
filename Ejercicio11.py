class Empleado:
    
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def mostrar(self):
        print("Empleado:", self.nombre)
        print("Salario:", self.salario)


class Supervisor(Empleado):

    def aumentar_salario(self, porcentaje):
        self.salario += self.salario * porcentaje / 100


class Gerente(Supervisor):

    def despedir(self, empleado):
        print("Empleado despedido:", empleado.nombre)


class Jubilado(Empleado):

    def jubilar(self):
        print(self.nombre, "se ha jubilado")


e1 = Supervisor("Ana", 2000)
e1.aumentar_salario(10)
e1.mostrar()