def sumarLista(listaDeNum):
    x = 0
    for i in listaDeNum:
        x += i
    return x

def calcularMedia(listaDeNum):
    return sumarLista(listaDeNum)/len(listaDeNum)


def recortarEnDosDecimas(num):
    return int(num*100)/ 100


def resta(x,y):
    return x-y


def listaSinRepetir(lista):
    listaSinRep = []
    for palabra in lista:
        if palabra not in listaSinRep:
            listaSinRep.append(palabra)
    return listaSinRep


def sacarElMayorDP(listaDeNum):
    mayorD = listaDeNum[0]
    mayorP = 0
    pos = 0

    for x in listaDeNum:
        if x > mayorD:
            mayorD = x
            mayorP = pos
        pos += 1
    return mayorD,mayorP

def sacaElMayorD(listaDeNum):
    mayor,pos = sacarElMayorDP(listaDeNum)
    return mayor

def sacaElMayorP(listaDeNum):
    mayor,pos = sacarElMayorDP(listaDeNum)
    return pos


def sacarElMenorDP(listaDeNum):
    menorD = listaDeNum[0]
    menorP = 0
    pos = 0

    for x in listaDeNum:
        if x < menorD:
            menorD = x
            menorP = pos
        pos += 1
    return menorD,menorP

def sacaElMenorD(listaDeNum):
    menor,pos = sacarElMenorDP(listaDeNum)
    return menor

def sacarElMenorP(listaDeNum):
    menor,pos = sacarElMenorDP(listaDeNum)
    return pos


def listaMayorMenorDP(listaDeNum):
    copiaD = listaDeNum[:]
    copiaP = []

    for i in range(len(listaDeNum)):
        copiaP.append(i)
    mayoraMenorD = []
    mayoraMenorP = []

    for i in range(len(listaDeNum)):
        pos = 0
        mayorD = copiaD[0]
        mayorP = 0
        for dato in copiaD:
            if dato > mayorD:
                mayorD = dato
                mayorP = pos
            pos += 1
        mayoraMenorD.append(mayorD)
        mayoraMenorP.append(copiaP[mayorP])
        copiaD.pop(mayorP)
        copiaP.pop(mayorP)
    return mayoraMenorD,mayoraMenorP

def listaMayorMenorD(listaDeNum):
    mayoraMenorD,mayoraMenorP = listaMayorMenorDP(listaDeNum)
    return mayoraMenorD

def listaMayorMenorP(listaDeNum):
    mayoraMenorD,mayoraMenorP = listaMayorMenorDP(listaDeNum)
    return mayoraMenorP


def listaMenorMayorDP(listaDeNum):
    copiaD = listaDeNum[:]
    copiaP = []

    for i in range(len(listaDeNum)):
        copiaP.append(i)
    menoraMayorD = []
    menoraMayorP = []

    for i in range(len(listaDeNum)):
        pos = 0
        menorD = copiaD[0]
        menorP = 0
        for dato in copiaD:
            if dato < menorD:
                menorD = dato
                menorP = pos
            pos += 1
        menoraMayorD.append(menorD)
        menoraMayorP.append(copiaP[menorP])
        copiaD.pop(menorP)
        copiaP.pop(menorP)
    return menoraMayorD,menoraMayorP

def listaMenorMayorD(listaDeNum):
    menoraMayorD,menoraMayorP = listaMenorMayorDP(listaDeNum)
    return menoraMayorD

def listaMenorMayorP(listaDeNum):
    menoraMayorD,menoraMayorP = listaMenorMayorDP(listaDeNum)  
    return menoraMayorP


def calcularMaxMini(listaDeNum):
    maxi=listaDeNum[0]
    mini=listaDeNum[0]

    for i in listaDeNum:
        if i>maxi:
            maxi=i
        if i<mini:
            mini=i
    return maxi,mini

def calcularMax(listaDeNum):
    maxi,mini= calcularMaxMini(listaDeNum)
    return maxi

def calcularMini(listaDeNum):
    maxi,mini= calcularMaxMini(listaDeNum)
    return mini


def verificarPar(num):
    verificar = True

    if num % 2 != 0:
        verificar = False
    return verificar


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







def recuerda():
    Metodos:
    len(v) → lee la longitud de la cadena.
    vstr.find(“x”) → “encontrar” el indice/posicion de la letra en la variable str.

    vstr.upper() → coloca toda la variable a mayúscula.
    vstr.lower() → coloca toda  la variable a minúscula.



    vstr.replace(“letra”,“reemplazo”) → “reemplaza” un tipo de letra por otra.
    vstr.split(“x”/v) → divide el str a partir del caracter indicaco, espacios por defecto.


    Listas:
    nomL = [d1,...,dX] → una lista es una variable que almacena varios datos.
    nomL[n] → hace referencia al dato concreto de la lista en la posición n.
    nomL.append(d) → añade un dato adicional a la lista ya creada.
    nomL.append(dY, dZ) → añade varios datos en ese orden.
    nomL.append([dY, dZ]) → añade una lista dentro de otra lista.
    nomL.insert(n, dY) → añade en la posición indicada, mueve a la derecha.
    nomL.pop(n) → elimina el dato de la posición n.
    nomL.remove(d) → elimina el primer dato en la lista exactamente igual.


    if __name__ == “__main__”: → Código que se ejecutará solo dentro del archivo.


    Tests:
    assert(nomF(parametro1, …, parametroN) condición): → Si es False detiene la función.

    Biblioteca matemáticas:
    import math → importar biblioteca matemáticas.
    round(v) → redondeo.
    math.ceil(v) → aproximación ↑.
    math.floor(v) → aproximación ↓.
    abs(v) → valor absoluto.
    pow(v, exponente) → potencia.
    math.sqrt(v) → raíz cuadrada.
    max(v1, v2, v3) → halla el valor máximo.
    min(v1, v2, v3) → halla el valor mínimo.


