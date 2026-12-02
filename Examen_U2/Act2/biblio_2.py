def crear_tablero():
    return [["-","-","-"],["-","-","-"],["-","-","-"]]

def mostrar_tablero(t):
    for fila in t:
        mostrar = ""
        for celda in fila:
            mostrar += celda + " "
        print(mostrar)

def colocar(t,fila,columna,ficha):
    verificar = "True"
    espacios = [0,1,2]

    

    if fila not in espacios or columna not in espacios:
        verificar = "False   (fuera)"

    elif t[fila][columna] != "-":
        verificar = "False   (ocupada)"

    else:
        t[fila][columna] = ficha
    return verificar

def fila_completa(t,ficha):
    gana = True
    bucle = True
    fila = 0
    while bucle and fila < 3:
        racha = 0
        for celda in t[fila]:
            if celda != ficha:
                gana = False
            else:
                racha += 1
        if racha == 3:
            bucle = False
        fila += 1
    return gana

def columna_completa(t,ficha):
    gana = True
    bucle = True
    columna = 0
    while bucle and columna < 3:
        racha = 0
        fila = 0
        while bucle and fila < 3:
            if t[fila][columna] != ficha:
                gana = False
                bucle = False
            else:
                racha += 1
            fila += 1
        if racha == 3:
            bucle = False
        columna += 1
    return gana
















