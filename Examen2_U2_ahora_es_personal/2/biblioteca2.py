def buscaRegalo(carta,nombre):
    regalo = "No está en la lista"
    pos = 0
    encontrado = False
    pedidos = carta.split(";")
    while not encontrado and pos < len(pedidos):
    
        if pedidos[pos].split(":")[0] == nombre:
            regalo = pedidos[pos].split(":")[1]
            encontrado = True
        pos += 1
    return regalo

def cuentaRegalo(carta,personas,regalo):
    pedidos = carta.split(";")
    conteo = 0
    pos = 0
    for pedido in pedidos:
        mirar = pedido.split(":")
        if mirar[0] in personas and mirar[1] == regalo:
            conteo += 1
        pos += 1
    return conteo #Los assert se comprueban en el fichero 2_2.py



def daDeAltaRegalo(carta,nombre,regalo,catalogo):
    aplicado = False
    cosas = catalogo.split(",")
    busqueda = buscaRegalo(carta,nombre)
    if regalo in cosas and busqueda == 'No está en la lista':
        if carta != "":
            carta += ";"
        carta += f"{nombre}:{regalo}"
        aplicado = True
        print(aplicado)
    return carta,aplicado


