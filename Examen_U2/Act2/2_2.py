import biblio_2

GANA_POR_FILA    = [["X","X","X"],["-","O","-"],["-","-","O"]]
GANA_POR_COLUMNA = [["X","O","-"],["X","O","-"],["X","-","-"]]
t = biblio_2.crear_tablero()

print(biblio_2.colocar(t,0,0,"X"))
print(biblio_2.colocar(t,0,0,"O"))
print(biblio_2.colocar(t,3,1,"X"))
biblio_2.mostrar_tablero(t)


t = biblio_2.crear_tablero()
print(biblio_2.colocar(t,0,0,"X"))
biblio_2.mostrar_tablero(t)