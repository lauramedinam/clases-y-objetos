class Animal:
    pass


class Vertebrado(Animal):
    pass


class Mamifero(Vertebrado):
    pass


class Carnivoro(Mamifero):
    pass


class Felino(Carnivoro):
    pass


class Gato(Felino):
    def sonido(self):
        print("Miau")


g = Gato()
g.sonido()