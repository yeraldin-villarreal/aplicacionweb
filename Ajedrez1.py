def dibujar_tablero(tamano, reina, bloqueos):
    for fila in range(tamano):
        for col in range(tamano):
            if (fila, col) == reina:
                print(" R ", end="")  # Reina
            elif (fila, col) in bloqueos:
                print(" X ", end="")  # Bloqueo
            else:
                print(" . ", end="") 
        print()
    print()

def contar_movimientos(tamano, reina, bloqueos):
    direcciones = [
        (-1, 0), (1, 0), (0, -1), (0, 1),   # Vertical y horizontal
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # Diagonales
    ]
    total = 0
    for dr, dc in direcciones:
        r, c = reina
        while True:
            r += dr
            c += dc
            if 0 <= r < tamano and 0 <= c < tamano:
                if (r, c) in bloqueos:
                    break
                total += 1
            else:
                break
    return total

# entrada del usuario
tamano = int(input("Ingrese el tamaño del tablero: "))
fila_reina = int(input("Ingrese la fila de la reina: "))
col_reina = int(input("Ingrese la columna de la reina: "))
reina = (fila_reina, col_reina)

bloqueos = []
num_bloqueos = int(input("¿Cuantos bloqueos quiere colocar?: "))

for i in range(num_bloqueos):
    fila_b = int(input(f"Fila del bloqueo {i+1} : "))
    col_b = int(input(f"Columna del bloqueo {i+1} : "))
    bloqueos.append((fila_b, col_b))

# dibujar y mostrar resultados
dibujar_tablero(tamano, reina, bloqueos)
movs = contar_movimientos(tamano, reina, bloqueos)
print(f"La reina puede moverse a {movs} casillas libres.")
