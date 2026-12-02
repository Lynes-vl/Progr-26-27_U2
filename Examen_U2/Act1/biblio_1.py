#Imprime el menú, sin recibir parámetros y sin devolver nada.
def mostrar_menu():
    print("""
===ELECCIONES SINDICALES===
1. Registrar votos
2. Sindicato más votado
3. Resultado agrupados
Introduce un número negativo para salir""")



#Actualiza la lista de sindicatos y votos comprobando que los votos sean mayor o igual a 0, recibe las dos listas y las devuelve actualizadas.
def registrar_votos(sindicatos,votos):
    nuevo = input("Introduzca un sindicato: ")
    sindicatos.append(nuevo)
    voto = int(input("Introduzca el número de votos registrados: "))
    while voto < 0:
        print("Error: introduce un entero mayor o igual que 0")
        voto = int(input("Introduzca el número de votos registrados: "))
    votos.append(voto)
    print(f"Ha sido introducido: {nuevo} con {voto} votos")

    return sindicatos,votos


#Saca el mayor y sus votos, recibe las listas sindicatos y votos y no devuelve
def mas_votado(sindicatos,votos):
    mayorP = sacarElMayorP(votos)
    nombre_mas_votado = sindicatos[mayorP]
    votos_del_mas_votado = votos[mayorP]
    return nombre_mas_votado, votos_del_mas_votado

#Recorre la lista de votos en busca del mayor o quedandose con el primero en caso de empate, recibiendo las listas de votos y devolviendo la posición del resultado en la lista.
def sacarElMayorP(listaDeNum):
    mayorD = listaDeNum[0]
    mayorP = 0
    pos = 0

    for x in listaDeNum:
        if x > mayorD:
            mayorD = x
            mayorP = pos
        pos += 1
    return mayorP



#Agrupa los sindicatos y los votos para que no se repitan y se mantengan en mayúscula, recibiendo las listas sindicatos y votos y devolviendo dos listas nuevas, las resultantes de agrupas los sindicatos y los votos.
def agrupar_votos(sindicatos,votos):
    verifidadosN = []
    verifidadosV = []

    for pos in range(len(sindicatos)):
        if sindicatos[pos].upper() not in verifidadosN:
            x = sindicatos[pos].upper()
            verifidadosN.append(x)
            verifidadosV.append(votos[pos])

        else:
            for ci in range(len(verifidadosN)):
                if sindicatos[pos].upper() == verifidadosN[ci]:
                    repetidoP = ci
            verifidadosV[repetidoP] = verifidadosV[repetidoP] + votos[pos]
    return verifidadosN,verifidadosV






