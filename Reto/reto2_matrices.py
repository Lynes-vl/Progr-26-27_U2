def menu():
    print("""==================
(A) crear tabla
(B) mostrar tabla
==================""")
    return input().upper()

def crearMatriz():
    matriz = []
    n=int(input(f"Introduce n para la matriz n x n: "))
    for fila in range(n):
        matriz.append([])
        for columna in range(n):
            matriz[fila].append((fila+1)*(columna+1))
    return matriz

def mostrarMatriz(matriz):
    for fila in matriz:
        mostrar=""
        for celda in fila:
            espacios = 5 - len(str(celda))
            mostrar += f"{" " * espacios}{celda}"
        print(mostrar)


while True:
    option = menu()
    match option:
        case "A":
            matriz = crearMatriz()
            print(matriz)
        case "B":
            mostrarMatriz(matriz)

