class Publicacion:
    
    def __init__(self, titulo, precio):
        self.titulo = titulo
        self.precio = precio

    def mostrar(self):
        print("Titulo:", self.titulo)
        print("Precio:", self.precio)


class Libro(Publicacion):

    def __init__(self, titulo, precio, paginas, anio):
        super().__init__(titulo, precio)
        self.paginas = paginas
        self.anio = anio

    def mostrar(self):
        super().mostrar()
        print("Paginas:", self.paginas)
        print("Año:", self.anio)


class Disco(Publicacion):

    def __init__(self, titulo, precio, duracion):
        super().__init__(titulo, precio)
        self.duracion = duracion

    def mostrar(self):
        super().mostrar()
        print("Duracion:", self.duracion)


libro = Libro("Python", 30, 500, 2024)
disco = Disco("Rock", 20, 60)

libro.mostrar()
print()
disco.mostrar()