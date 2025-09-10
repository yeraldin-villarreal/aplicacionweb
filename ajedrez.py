def crear_tablero(n, reina, bloqueo):
    tablero = [["." for _ in range(n)] for _ in range(n)]
    tablero[reina[0]][reina[1]] = "R"  # Reina
    tablero[bloqueo[0]][bloqueo[1]] = "X"  # Bloqueo
    return tablero

def mostrar_tablero(tablero):
    for fila in tablero:
        print(" ".join(fila))
    print()

def calcular_movimientos(n, reina, bloqueo):
    movimientos = 0
    direcciones = [
        (-1, 0), (1, 0), (0, -1), (0, 1),  # vertical y horizontal
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # diagonales
    ]

    for dx, dy in direcciones:
        x, y = reina
        while True:
            x += dx
            y += dy
            if x < 0 or y < 0 or x >= n or y >= n:
                break
            if (x, y) == bloqueo:
                break
            movimientos += 1

    return movimientos

# Entrada de datos
n = int(input("Tamaño del tablero: "))
fila_reina = int(input("Fila de la reina: "))
col_reina = int(input("Columna de la reina: "))
fila_bloqueo = int(input("Fila del bloqueo: "))
col_bloqueo = int(input("Columna del bloqueo: "))

# Posiciones
reina = (fila_reina, col_reina)
bloqueo = (fila_bloqueo, col_bloqueo)

# Crear y mostrar tablero
tablero = crear_tablero(n, reina, bloqueo)
mostrar_tablero(tablero)

# Calcular movimientos posibles
movimientos = calcular_movimientos(n, reina, bloqueo)
print(f"La reina puede moverse a {movimientos} casillas.")

