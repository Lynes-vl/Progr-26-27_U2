def imprimirMatrizCruda(matriz):
    for fila in matriz:
        print(fila)


def imprimirMatrizLimpia(matriz):
    for fila in matriz:
        mostrar=""
        for celda in fila:
            espacios = 5 - len(str(celda))
            mostrar += f"{" " * espacios}{celda}"
        print(mostrar)