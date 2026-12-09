import biblioteca2
CARTA = "ana:bici;luis:balon;marta:bici;omar:libro"
CATALOGO = "bici,balon,puzle,libro,patines,consola"
GRUPO = ["ana","marta", "eva"]

print(biblioteca2.buscaRegalo(CARTA,"luis"))
print(biblioteca2.buscaRegalo(CARTA,"omar"))
print(biblioteca2.buscaRegalo(CARTA,"eva"))
print(biblioteca2.buscaRegalo("","ana"))