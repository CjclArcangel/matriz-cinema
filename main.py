def sistema_reservas():
    sala = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]

    print("=== Sistema de Reserva de Asientos ===")

    fila = int(input("Ingrese fila (0 - 2): "))
    columna = int(input("Ingrese columna (0 - 3): "))

    if fila in range(3) and columna in range(4):
        sala[fila][columna] = 1
        print(f"\nEl asiento ({fila}, {columna}) ha sido reservado.\n")
    else:
        print("\nLa posición ingresada no es válida.\n")

    print("Estado de la sala")
    print("-------------------------------")

    for fila_asientos in sala:
        for asiento in fila_asientos:
            print(asiento, end=" ")
        print()

    print("-------------------------------")


if __name__ == "__main__":
    sistema_reservas()
