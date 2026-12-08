def menu():
    print("""======================================
A. Añadir canción
B. Duración total
C. Canciones que caben en un tiempo
Z. Salir
======================================""")
    return input().upper()


def anadir(titulos, duraciones, titulo, segundos):
    validez = False

    if titulo not in titulos:
        validez = True
        titulos.append(titulo)
        duraciones.append(segundos)
    return validez


def duracion_total(duraciones):
    total = 0

    for x in duraciones:
        total += x

    minutos = total // 60
    segundos = total % 60
    return minutos,segundos


def cuantas_caben(duraciones, limite):
    caben = 0
    conteo = 0
    cancion = 0
    espacio = True
    tiempo = 0

    while espacio and cancion < len(duraciones):
        conteo += duraciones[cancion]

        if conteo <= limite:
            caben += 1
            tiempo = conteo

        else:
            espacio = False

        cancion += 1

    sobra = limite - tiempo
    return caben,sobra