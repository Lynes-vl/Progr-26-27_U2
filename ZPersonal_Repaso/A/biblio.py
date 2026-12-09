#1
def devuelveElemento(matriz,fila,columa):
    elemento = matriz[fila][columa]
    return elemento

def devuelveFila(matriz,fila):
    x = []
    for c in matriz[fila]:
        x.append(c)
    return x

def devuelveColumna(matriz,columna):
    x = []
    for i in matriz:
        x.append(i[columna])
    return x
#2-----------------------------------------------------------------
def mayoresQue(matriz,valor):
    mayores = 0
    for fila in matriz:
        for celda in fila:
            if celda > valor:
                mayores += 1

    return mayores
#3-----------------------------------------------------------------
def multiplosDe3(matriz):
    lista = []
    for fila in matriz:
        for celda in fila:
            if celda % 3 == 0:
                lista.append(celda)
    return lista
#4-----------------------------------------------------------------
def sumaColumnasImpares(matriz):
    total=0
    for columna in range(1,len(matriz[0]),2):
        total +=sumaColumna(matriz,columna)
        
    return total

def sumaColumna(matriz,columna):
    suma = 0
    for i in range(len(matriz)):
        suma += matriz[i][columna]
    return suma
#5-----------------------------------------------------------------
def minimoFila(matriz,fila):
    minimo = matriz[fila][0]
    for celda in matriz[fila]:
        if celda < minimo:
            minimo = celda
    return minimo

def minimoTotal(matriz):
    minimo = matriz[0][0]
    for fila in range(len(matriz)):
        x = minimoFila(matriz,fila)
        if x < minimo:
            minimo = x
    return minimo
#6-----------------------------------------------------------------
def Traspuesta(matriz):
    traspuesta = []
    for columna in range(len(matriz[0])):
        traspuesta.append(devuelveColumna(matriz,columna))
    return traspuesta
#7-----------------------------------------------------------------
def esCuadrada(matriz):
    cuadrada = False
    if len(matriz) == len(matriz[0]):
        cuadrada = True
    return cuadrada

def devuelveDiagonalPrincipal(matriz):
    diagonal = []
    if len(matriz) == len(matriz[0]):
        diagonal = []
        for i in range(len(matriz)):
            diagonal.append(matriz[i][i])
    return diagonal

def devuelveDiagonalSecundaria(matriz):
    diagonal = []
    if len(matriz) == len(matriz[0]):
            diagonal = []
            fila = 0
            for i in range(len(matriz))[::-1]:
                diagonal.append(matriz[fila][i])
                fila += 1
    return diagonal

def sumaDiagonal(matriz,esPrincipal):
    suma = 0
    if esPrincipal:
        for x in devuelveDiagonalPrincipal(matriz):
            suma += x

    else:
        for x in devuelveDiagonalSecundaria(matriz):
            suma += x
    return suma
#8-----------------------------------------------------------------
def tablaDeMultiplicar():
    matriz = []
    for fila in range(5):
        matriz.append([])
        for columna in range(6):
            matriz[fila].append((fila+1) * (columna+1))
    return matriz





