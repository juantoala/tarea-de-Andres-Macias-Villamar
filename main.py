class Cliente:
    def __init__(self, nombre: str, apellido: str, genero: str, ocupacion: str):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__genero = genero
        self.__ocupacion = ocupacion

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def apellido(self):
        return self.__apellido

    @apellido.setter
    def apellido(self, valor):
        self.__apellido = valor

    @property
    def genero(self):
        return self.__genero

    @genero.setter
    def genero(self, valor):
        self.__genero = valor

    @property
    def ocupacion(self):
        return self.__ocupacion

    @ocupacion.setter
    def ocupacion(self, valor):
        self.__ocupacion = valor

    def __str__(self):
        return f'Datos del Cliente: {self.__nombre} {self.__apellido} | Género: {self.__genero} | Profesión: {self.__ocupacion}'


if __name__ == '__main__':
    persona = Cliente(nombre="Elena", apellido="Rodríguez", genero="Femenino", ocupacion="Ingeniera")

    print(f"Editando información de: {persona.nombre}")

    persona.ocupacion = "Gerente de Proyectos"

    print(persona)