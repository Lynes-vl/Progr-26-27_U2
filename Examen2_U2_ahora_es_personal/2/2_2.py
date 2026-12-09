import biblioteca2
CARTA = "ana:bici;luis:balon;marta:bici;omar:libro"
CATALOGO = "bici,balon,puzle,libro,patines,consola"
GRUPO = ["ana","marta", "eva"]

prueba1 = biblioteca2.cuentaRegalo(CARTA,GRUPO,"bici")
assert prueba1 == 2

prueba2 = biblioteca2.cuentaRegalo(CARTA,GRUPO,"libro")
assert prueba2 == 0

prueba3 = biblioteca2.cuentaRegalo(CARTA,["omar","luis"],"libro")
assert prueba3 == 1

prueba4 = biblioteca2.cuentaRegalo(CARTA,[],"bici")
assert prueba4 == 0