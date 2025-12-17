class Obras:
    def __init__(self, id, titulo, nombre, nacionalidad, fecha_nacimiento ,fecha_muerte, departamento, classification, anio_creacion, imagen):
        self.id = id
        self.titulo = titulo
        self.nombre = nombre
        self.nacionalidad = nacionalidad
        self.fecha_nacimiento = fecha_nacimiento
        self.fecha_muerte = fecha_muerte
        self.departamento = departamento
        self.classification = classification
        self.anio_creacion = anio_creacion
        self.imagen = imagen


    def show(self):
        print(f"ID: {self.id}")
        print(f"Titulo: {self.titulo}")
        print(f"Artista: {self.nombre}")
        print(f"Nacionalidad: {self.nacionalidad}")
        print(f"Fecha de nacimiento: {self.fecha_nacimiento}")
        print(f"Fecha de muerte: {self.fecha_muerte}")
        print(f"Departamento: {self.departamento}")
        print(f"Clasificacion: {self.classification}")
        print(f"Ano de creacion: {self.anio_creacion}")
        print(f"Url de la obra: {self.imagen}")


    def resumen(self):
        print(f"\tID: {self.id}--------{self.titulo}--------{self.nombre}")

        