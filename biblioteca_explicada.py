def sumar_Lista(listaDeNum):
    x = 0

    for i in listaDeNum:
        x += i
    return x

def calcular_Media(listaDeNum):
    return sumar_Lista(listaDeNum)/len(listaDeNum)


def recortar_En_Dos_Decimas(num):
    return int(num*100)/ 100


def resta(x,y):
    return x-y


def lista_Sin_Repetir(lista):
    listaSinRep = []

    for palabra in lista:

        if palabra not in listaSinRep:
            listaSinRep.append(palabra)
    return listaSinRep


def sacar_Mayor_DP(listaDeNum):
    mayorD = listaDeNum[0]
    mayorP = 0
    pos = 0

    for x in listaDeNum:

        if x > mayorD:
            mayorD = x
            mayorP = pos
        
        pos += 1
    return mayorD,mayorP

def saca_Mayor_D(listaDeNum):
    mayor,pos = sacar_Mayor_DP(listaDeNum)
    return mayor

def saca_Mayor_P(listaDeNum):
    mayor,pos = sacar_Mayor_DP(listaDeNum)
    return pos


def sacar_Menor_DP(listaDeNum):
    menorD = listaDeNum[0]
    menorP = 0
    pos = 0

    for x in listaDeNum:

        if x < menorD:
            menorD = x
            menorP = pos
        
        pos += 1
    return menorD,menorP

def saca_Menor_D(listaDeNum):
    menor,pos = sacar_Menor_DP(listaDeNum)
    return menor

def sacar_Menor_P(listaDeNum):
    menor,pos = sacar_Menor_DP(listaDeNum)
    return pos


def lista_Mayor_Menor_DP(listaDeNum):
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

def lista_Mayor_Menor_D(listaDeNum):
    mayoraMenorD,mayoraMenorP = lista_Mayor_Menor_DP(listaDeNum)
    return mayoraMenorD

def lista_Mayor_Menor_P(listaDeNum):
    mayoraMenorD,mayoraMenorP = lista_Mayor_Menor_DP(listaDeNum)
    return mayoraMenorP


def lista_Menor_Mayor_DP(listaDeNum):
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

def lista_Menor_Mayor_D(listaDeNum):
    menoraMayorD,menoraMayorP = lista_Menor_Mayor_DP(listaDeNum)
    return menoraMayorD

def lista_Menor_Mayor_P(listaDeNum):
    menoraMayorD,menoraMayorP = lista_Menor_Mayor_DP(listaDeNum)  
    return menoraMayorP


def calcular_Max_y_Mini(listaDeNum):
    maxi=listaDeNum[0]
    mini=listaDeNum[0]

    for i in listaDeNum:

        if i>maxi:
            maxi=i
        
        if i<mini:
            mini=i
    return maxi,mini

def calcular_Max(listaDeNum):
    maxi,mini= calcular_Max_y_Mini(listaDeNum)
    return maxi

def calcular_Mini(listaDeNum):
    maxi,mini= calcular_Max_y_Mini(listaDeNum)
    return mini


def verificar_Par(num):
    verificar = True

    if num % 2 != 0:
        verificar = False
    return verificar


def imprimir_Matriz_Cruda(matriz):
    for fila in matriz:
        print(fila)


def imprimir_Matriz_Limpia(matriz):
    for fila in matriz:
        mostrar=""

        for celda in fila:
            espacios = 5 - len(str(celda))
            mostrar += f"{" " * espacios}{celda}"
        print(mostrar)


def fila_completa(matriz,x):
    filaCompleta = False
    fila = 0
    
    nDeCeldasPorFila = len(matriz[0])
    nDeCeldasPorColumna = len(matriz)

    while not filaCompleta and fila < nDeCeldasPorColumna: #Buscar por toda la matríz fila por fila
        racha = 0 #Reinicio del conteo

        for celda in matriz[fila]: #Pasar celda por celda de cada fila
            if celda == x: #Si coincide
                racha += 1  #Contar cuantas celdas coinciden
        
        if racha == nDeCeldasPorFila: #Si condición
            filaCompleta = True
        #Cambio de fila
        fila += 1
    return filaCompleta


def columna_completa(matriz,x):
    columnaCompleta = False
    columna = 0
    nDeCeldasPorFila = len(matriz[0])
    nDeCeldasPorColumna = len(matriz)

    while not columnaCompleta and columna < nDeCeldasPorFila: #Buscar por toda la matríz columna por columna
        racha = 0 #Reinicio del conteo
        fila = 0 #Reinicio de la fila

        while not columnaCompleta and fila < nDeCeldasPorColumna: #Buscar en la misma columna fila por fila

            if matriz[fila][columna] == x: #Si coincide
                racha += 1 #contar cuantas celdas coinciden
            fila += 1 #Cambiar de fila
        
        if racha == nDeCeldasPorColumna: #Si condición
            columnaCompleta = True
        
        columna += 1 #Cambiar de columna
    return columnaCompleta


