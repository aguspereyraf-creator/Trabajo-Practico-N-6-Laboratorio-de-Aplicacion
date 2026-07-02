import random

# Datos para generar figuritas
jugadores = [
    "Messi", "Di Maria", "Mbappe", "Haaland", "Vinicius",
    "Bellingham", "De Paul", "Julian Alvarez", "Enzo Fernandez",
    "Modric", "Lewandowski", "Neymar", "Lautaro"
]

equipos = [
    "Argentina", "Francia", "Brasil", "España",
    "Alemania", "Inglaterra", "Portugal"
]


class Figurita:
    def __init__(self, id, nombre_jugador, equipo):
        self.id = id
        self.nombre_jugador = nombre_jugador
        self.equipo = equipo

    def __str__(self):
        return f"ID {self.id} - {self.nombre_jugador} ({self.equipo})"


class Sobre:
    def __init__(self):
        self.contenido = []
        self.generar_figuritas()

    def generar_figuritas(self):
        self.contenido = []

        for _ in range(5):
            figurita = Figurita(
                random.randint(1, 100),
                random.choice(jugadores),
                random.choice(equipos)
            )

            self.contenido.append(figurita)


class Album:
    def __init__(self, propietario):
        self.propietario = propietario
        self.figuritas_pegadas = []

    def pegar_figurita(self, fig):

        for f in self.figuritas_pegadas:
            if f.id == fig.id:
                return False

        self.figuritas_pegadas.append(fig)
        return True

    def contar_faltantes(self):
        return 100 - len(self.figuritas_pegadas)

    def mostrar_album(self):

        if len(self.figuritas_pegadas) == 0:
            print("El álbum está vacío.")
            return

        print("\nFIGURITAS PEGADAS:")

        for fig in self.figuritas_pegadas:
            print(fig)