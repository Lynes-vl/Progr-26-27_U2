#apartado 3
def fila_completa(t,ficha):
    gana = False
    fila = 0
    while not gana and fila < 3:
        racha = 0
        for celda in t[fila]:
            if celda == ficha:
                racha += 1
        if racha == 3:
            gana = True
        fila += 1
    return gana

GANA_POR_FILA    = [["X","X","X"],["-","O","-"],["-","-","O"]]
GANA_POR_COLUMNA = [["X","O","-"],["X","O","-"],["X","-","-"]]
t = [["-","-","-"],["-","-","-"],["-","-","-"]]

print(fila_completa(GANA_POR_FILA,"X"))
print(fila_completa(GANA_POR_FILA,"O"))
print(fila_completa(GANA_POR_COLUMNA,"X"))


#apartado 4
def columna_completa(t,ficha):
    gana = False
    columna = 0
    while not gana and columna < 3:
        racha = 0
        fila = 0
        while not gana and fila < 3:
            if t[fila][columna] == ficha:
                racha += 1
            fila += 1
        if racha == 3:
            gana = True
        columna += 1
    return gana

GANA_POR_FILA    = [["X","X","X"],["-","O","-"],["-","-","O"]]
GANA_POR_COLUMNA = [["X","O","-"],["X","O","-"],["X","-","-"]]
t = [["-","-","-"],["-","-","-"],["-","-","-"]]

print(columna_completa(GANA_POR_COLUMNA,"X"))
print(columna_completa(GANA_POR_COLUMNA,"O"))
print(columna_completa(GANA_POR_FILA,"X"))