class Deportes:
    def jugar(self):
        print("Jugando deporte")


class Futbol(Deportes):
    pass


class Baloncesto(Deportes):
    pass


class Volleyball(Deportes):
    pass


f = Futbol()
f.jugar()