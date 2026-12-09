import biblioteca2
CARTA = "ana:bici;luis:balon;marta:bici;omar:libro"
CATALOGO = "bici,balon,puzle,libro,patines,consola"


print("Registro en la carta de Navidad")
num = int(input("¿Cuántas peticiones quieres registrar? "))
for i in range(num):
    nombre = input("Introduce el nombre de la persona: ")
    regalo = input(f"Introduce un regalo de entre estos:[{CATALOGO}]: ")
    CARTA,aplicado = biblioteca2.daDeAltaRegalo(CARTA,nombre,regalo,CATALOGO)
    if aplicado:
        print("Regalo añadido")
    else:
        print("No se ha podido añadir el regalo")
print(f"Carta: {CARTA}")