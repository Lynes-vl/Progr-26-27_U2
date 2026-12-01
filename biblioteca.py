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



