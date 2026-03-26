class Libro:
    
    def __init__(self, titulo):
        self.titulo = titulo

class Literatura(Libro):
    pass

class Tecnologia(Libro):
    pass

class Humanidades(Libro):
    pass


l1 = Literatura("Don Quijote")
l2 = Tecnologia("Python Básico")

print(l1.titulo)
print(l2.titulo)