from logica_album import Album, Sobre


def main():

    nombre = input("Ingresá el nombre del propietario: ")

    mi_album = Album(nombre)

    sobre_actual = None

    while True:

        print("\n===== ÁLBUM DE FIGURITAS =====")
        print("1. Abrir sobre")
        print("2. Pegar figuritas")
        print("3. Ver álbum")
        print("4. Ver faltantes")
        print("5. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":

            sobre_actual = Sobre()

            print("\n¡Abriste un sobre!")

            for f in sobre_actual.contenido:
                print(f)

        elif opcion == "2":

            if sobre_actual:

                print("\nPegando figuritas...")

                for f in sobre_actual.contenido:

                    if mi_album.pegar_figurita(f):
                        print(f"Pegada → {f.nombre_jugador}")

                    else:
                        print(f"Repetida → {f.nombre_jugador}")

                sobre_actual = None

            else:
                print("No tenés sobres abiertos.")

        elif opcion == "3":

            mi_album.mostrar_album()

        elif opcion == "4":

            faltan = mi_album.contar_faltantes()

            print(f"Te faltan {faltan} figuritas para completar el álbum.")

            if faltan == 0:
                print("¡Completaste el álbum!")

        elif opcion == "5":

            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


main()