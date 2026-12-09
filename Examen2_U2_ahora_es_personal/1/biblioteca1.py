#Imprime le menú, no recibe ni devuelve nada.
def muestraMenu():
    print("""=== GENERACIÓN DE PERMISOS ===
Escriba una de estas palabras para ejequtar las siguientes opciones:
ls  Para ver los permisos de todos los recursos
num  Para ver el valor numérico de un recurso
chmod  Para cambiar los permisos de un recurso
exit  Si deseas salir y terminar el programa""")

#pasa permisos a texto, recibe una fial de un recurso y devuelve sus permisos.
def calculaPermisosATexto(fila):
    mostrar = ""
    for x in fila:
        mostrar += x
    return mostrar

#imprime la lista de permisos, recibe los permisos y recursos y no devuelve nada.
def ejecutaLs(permisos,recursos):
    for i in range(len(recursos)):
        print(f"{calculaPermisosATexto(permisos[i])}  {recursos[i]}")

#saca en númerodel permiso, recibe los permisos de un recurso y devuelve el número que le corresponde.
def calculaValorNumericoChmod(fila):
    total = 0
    for x in fila:
        match x:
            case "x":
                total += 1
            case "w":
                total += 2
            case "r":
                total += 4
    return total

#imprime el recurso y su valor numérico, recibe permisos y recursos y no devuelve nada.
def muestraValorNumerico(permisos,recursos):
    pos = int(input("Introduzca la posición del recurso: "))
    while pos < 0 or pos >2:
        pos = int(input("Introduzca la posición del recurso: "))
    print(f"{recursos[pos]}: {calculaValorNumericoChmod(permisos[pos])}")

#cambia los permisos del recurso, recibe permisos, posición de un recurso y un nª del 0 al 7 y devuelve los permisos de ese recurso.
def modificaPermisos(permisos,r,numero):
    lista = ["-","-","-"]

    match numero:
        case 0:
            lista
        case 1:
            lista[2] = "x"
        case 2:
            lista[1] = "w"
        case 3:
            lista[2] = "x"
            lista[1] = "w"
        case 4:
            lista[0] = "r"
        case 5:
            lista[0] = "r"
            lista[2] = "x"
        case 6:
            lista[0] = "r"
            lista[1] = "w"
            lista[2] = "x"
    permisos[r] = lista
    return permisos

#
def ejecutaChmod(Recursos,p):
    numero = int(input("Introduce un número de permisos(0-7): "))
    pos = int(input("Introduce la posición del recurso: "))
    modificaPermisos(p,pos,numero)














































