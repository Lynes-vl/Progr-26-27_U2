import random
#1-----------------------------------------------------------------
def generaVentas():
    matriz = []
    for fila in range(6):
        matriz.append([])
        for columna in range(7):
            matriz[fila].append(random.randint(50,500))
    return matriz
#2-----------------------------------------------------------------
def mejorDia(matriz):
    
    semana = 0
    mayor = matriz[0][0]
    for j in matriz:
        dia = 0
        for i in j:
            if i > mayor:
                mayor = i
                mDia = dia
                mSemana = semana
            dia += 1
        semana += 1
    return mayor,mSemana,mDia
#3-----------------------------------------------------------------
def totalPorSemana(matriz):
    total = []
    for semana in matriz:
        suma = 0
        for dia in semana:
            suma += dia
        total.append(suma)
    return total
#4-----------------------------------------------------------------
def semanaMasVentas(matriz):
    totalSemanas = totalPorSemana(matriz)
    semana = 0
    mayor = totalSemanas[0]
    for valor in totalSemanas:
        if valor > mayor:
            mayor = valor
            semanaM = semana
        semana +=1
    return semanaM
#5-----------------------------------------------------------------
def calculaMediaColumna(matriz):
    suma = 0
    for fila in matriz:
        for dia in fila:
            suma += dia
    media = suma/len(matriz[0])
    return media
        















