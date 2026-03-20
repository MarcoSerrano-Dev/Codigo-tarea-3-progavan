# Material
class Material:
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible):
        self.idMaterial = idMaterial
        self.titulo = titulo
        self.añoPublicacion = añoPublicacion
        self.disponible = disponible

class Libro(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible, autor, isbn, genero):
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.autor = autor
        self.isbn = isbn
        self.genero = genero

class Revista(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible, edicion, periodicidad):
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.edicion = edicion
        self.periodicidad = periodicidad

class MaterialDigital(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible, tipoArchivo, urlDescarga, tamañoMB):
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.tipoArchivo = tipoArchivo
        self.urlDescarga = urlDescarga
        self.tamañoMB = tamañoMB

# Usuarios y Sucursales
class Persona:
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

class Usuario(Persona):
    def __init__(self, nombre, documento, limitePrestamos):
        super().__init__(nombre, documento)
        self.limitePrestamos = limitePrestamos
        self.listaActiva = []

class Sucursal:
    def __init__(self, idSucursal, nombre):
        self.idSucursal = idSucursal
        self.nombre = nombre
        self.catalogoLocal = []

class Bibliotecario(Persona):
    def __init__(self, nombre, documento):
        super().__init__(nombre, documento)

    def gestionarPrestamo(self):
        print("El bibliotecario", self.nombre, "está gestionando un préstamo en el sistema.")

    def transferirMaterial(self, sucursalDestino):
        print("El bibliotecario", self.nombre, "transfirió el material a la", sucursalDestino.nombre)

# Préstamos y Penalizaciones
class Prestamo:
    def __init__(self, idPrestamo, fechaInicio, fechaDevolucion, usuario, material):
        self.idPrestamo = idPrestamo
        self.fechaInicio = fechaInicio
        self.fechaDevolucion = fechaDevolucion
        self.usuario = usuario
        self.material = material

class Penalizacion:
    def __init__(self, monto, motivo, pagada):
        self.monto = monto
        self.motivo = motivo
        self.pagada = pagada

    def calcularMulta(self):
        print("Calculando multa por:", self.motivo, "- Monto: $", self.monto)

    def bloquearUsuario(self):
        print("El usuario ha sido bloqueado porque la multa no está pagada:", self.pagada)

class Catalogo:
    def __init__(self):
        self.listaGeneral = []

    def buscarPorAutor(self, autor):
        print("Buscando en el catálogo todos los materiales del autor:", autor)

    def buscarEnTodasSucursales(self, titulo):
        print("Buscando el material '", titulo, "' en todas las sucursales disponibles.")