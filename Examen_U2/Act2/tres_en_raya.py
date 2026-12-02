import biblio_2
#Apartado 1
GANA_POR_FILA    = [["X","X","X"],["-","O","-"],["-","-","O"]]
GANA_POR_COLUMNA = [["X","O","-"],["X","O","-"],["X","-","-"]]

biblio_2.mostrar_tablero(GANA_POR_FILA)
biblio_2.mostrar_tablero(biblio_2.crear_tablero())


#Apartado 2
t = biblio_2.crear_tablero()

print(biblio_2.colocar(t,0,0,"X"))
print(biblio_2.colocar(t,0,0,"O"))
print(biblio_2.colocar(t,3,1,"X"))
biblio_2.mostrar_tablero(t)


t = biblio_2.crear_tablero()
print(biblio_2.colocar(t,0,0,"X"))
biblio_2.mostrar_tablero(t)


#Apartado 3
t = biblio_2.crear_tablero()
print(biblio_2.fila_completa(GANA_POR_FILA,"X"))
print(biblio_2.fila_completa(GANA_POR_FILA,"O"))
print(biblio_2.fila_completa(GANA_POR_COLUMNA,"X"))


#apartado 4
t = biblio_2.crear_tablero()
print(biblio_2.columna_completa(GANA_POR_COLUMNA,"X"))
print(biblio_2.columna_completa(GANA_POR_COLUMNA,"O"))
print(biblio_2.columna_completa(GANA_POR_FILA,"X"))