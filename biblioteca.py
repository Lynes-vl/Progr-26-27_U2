#Números-------------------------------------------------------------------------------------------------------------------------------------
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


def verificar_Par(num):
    verificar = True

    if num % 2 != 0:
        verificar = False
    return verificar


#Tiempos------------------------------------------------------------------------------------------------------------------------------------
def segundos_A_Tiempo(total):
    h = total//3600
    minut = (total%3600)//60
    s = (total%3600)%60
    return h,minut,s


def minutos_A_Tiempo(total):
    h = total//60
    minut = total%60
    s = total * 60
    return h,minut,s


def horas_A_Tiempo(total):
    h = total
    minut = total * 60
    s = total * 3600
    return h,minut,s



#Listas--------------------------------------------------------------------------------------------------------------------------------------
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

def sacar_Mayor_D(listaDeNum):
    mayor,pos = sacar_Mayor_DP(listaDeNum)
    return mayor

def sacar_Mayor_P(listaDeNum):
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

def sacar_Menor_D(listaDeNum):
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



#Matrices------------------------------------------------------------------------------------------------------------------------------------------------
def imprimir_Matriz_Cruda(matriz):
    for fila in matriz:
        print(fila)


def imprimir_Matriz_Limpia(matriz):
    for fila in matriz:
        mostrar=""

        for celda in fila:
            espacios = 5 - len(str(celda))
            mostrar += f"{' ' * espacios}{celda}"
        print(mostrar)


def comprobar_Fila_Completa(matriz,x):
    filaCompleta = False
    fila = 0
    
    nDeCeldasPorFila = len(matriz[0])
    nDeCeldasPorColumna = len(matriz)

    while not filaCompleta and fila < nDeCeldasPorColumna:
        racha = 0

        for celda in matriz[fila]:
            if celda == x:
                racha += 1
        
        if racha == nDeCeldasPorFila:
            filaCompleta = True
        
        fila += 1
    return filaCompleta


def comprobar_Columna_Completa(matriz,x):
    columnaCompleta = False
    columna = 0
    nDeCeldasPorFila = len(matriz[0])
    nDeCeldasPorColumna = len(matriz)

    while not columnaCompleta and columna < nDeCeldasPorFila:
        racha = 0
        fila = 0

        while not columnaCompleta and fila < nDeCeldasPorColumna:

            if matriz[fila][columna] == x:
                racha += 1
            fila += 1
        
        if racha == nDeCeldasPorColumna:
            columnaCompleta = True
        
        columna += 1
    return columnaCompleta


def sacar_Columna(matriz,columna):
    x = []
    for i in matriz:
        x.append(i[columna])
    return x

def Traspuesta(matriz):
    traspuesta = []
    for columna in range(len(matriz[0])):
        traspuesta.append(sacar_Columna(matriz,columna))
    return traspuesta
















