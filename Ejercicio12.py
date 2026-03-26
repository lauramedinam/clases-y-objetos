class Vehiculo:
    def mover(self):
        print("El vehículo se mueve")


class Transporte:
    def transportar(self):
        print("Transportando personas")


class Lujo:
    def confort(self):
        print("Vehículo de lujo")


class Automovil(Vehiculo, Transporte, Lujo):
    pass


auto = Automovil()
auto.mover()
auto.transportar()
auto.confort()