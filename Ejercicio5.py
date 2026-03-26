class Matriz:
    
    def __init__(self, a=0, b=0, c=0, d=0):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def det(self):
        return self.a*self.d - self.b*self.c

    def esCero(self):
        return self.det() == 0

    def inversa(self):
        determinante = self.det()

        if determinante == 0:
            print("No tiene inversa")
            return None

        inv = Matriz(
            self.d/determinante,
            -self.b/determinante,
            -self.c/determinante,
            self.a/determinante
        )

        return inv

    def mostrar(self):
        print(self.a, self.b)
        print(self.c, self.d)


m = Matriz(1,2,3,4)
print("Determinante:", m.det())

inv = m.inversa()
if inv:
    print("Matriz inversa:")
    inv.mostrar()