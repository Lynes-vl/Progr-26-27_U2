import biblioteca2
CARTA = "ana:bici;luis:balon;marta:bici;omar:libro"
CATALOGO = "bici,balon,puzle,libro,patines,consola"
GRUPO = ["ana","marta", "eva"]

print(biblioteca2.daDeAltaRegalo(CARTA,"eva","puzle",CATALOGO))
print(biblioteca2.daDeAltaRegalo(CARTA,"eva","dron",CATALOGO))
print(biblioteca2.daDeAltaRegalo(CARTA,"eva","bal",CATALOGO))
print(biblioteca2.daDeAltaRegalo(CARTA,"luis","puzle",CATALOGO))
print(biblioteca2.daDeAltaRegalo("","eva","patines",CATALOGO))