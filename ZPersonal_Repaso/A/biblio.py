def devuelveElemento(matriz,fila,columa):
    elemento = matriz[fila][columa]
    return elemento

def devuelveFila(matriz,fila):
    x = ""
    for c in matriz[fila]:
        x += f"{c} "
    return x

def devuelveColumna(matriz,columna):
    x = []
    for i in matriz:
        valor = i[columna]
        x.append(valor)
    return x
#-----------------------------------------------------------------
def mayoresQue(matriz,valor):
    mayores = 0
    for fila in matriz:
        for celda in fila:
            if celda > valor:
                mayores += 1

    return mayores
#-----------------------------------------------------------------
def multiplosDe3(matriz):
    lista = []
    for fila in matriz:
        for celda in fila:
            if celda % 3 == 0:
                lista.append(celda)
    return lista
#-----------------------------------------------------------------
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
#-----------------------------------------------------------------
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
#-----------------------------------------------------------------
def Traspuesta(matriz):
    traspuesta = []
    for columna in range(len(matriz[0])):
        traspuesta.append(devuelveColumna(matriz,columna))
    return traspuesta
#-----------------------------------------------------------------
def esCuadrada(matriz):
    cuadrada = False
    if len(matriz) == len(matriz[0]):
        cuadrada = True
    return cuadrada

def devuelveDiagonalPrincipal(matriz):
    diagonal = []
    if len(matriz) == len(matriz[0]):
        diagonal = ""
        for i in range(len(matriz)):
            diagonal.append(matriz[i][i])
    return diagonal

def devuelveDiagonalSecundaria(matriz):
    diagonal = []
    if len(matriz) == len(matriz[0]):
            diagonal = ""
            fila = 0
            for i in range(len(matriz))[::-1]:
                diagonal.append(matriz[fila][i])
                fila += 1
    return diagonal









