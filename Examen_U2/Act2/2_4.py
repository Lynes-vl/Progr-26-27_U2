import biblio_2

GANA_POR_FILA    = [["X","X","X"],["-","O","-"],["-","-","O"]]
GANA_POR_COLUMNA = [["X","O","-"],["X","O","-"],["X","-","-"]]
t = biblio_2.crear_tablero()

print(biblio_2.columna_completa(GANA_POR_COLUMNA,"X"))
print(biblio_2.columna_completa(GANA_POR_COLUMNA,"O"))
print(biblio_2.columna_completa(GANA_POR_FILA,"X"))
