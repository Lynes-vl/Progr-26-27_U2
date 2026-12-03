def calcular_ingresos(ventas, nombreProducto):
    fila = getProducto(ventas, nombreProducto)
    if fila == []:
        total = []
    else:
        num = float(fila[1]) * fila[2]
        total = int(num*100)/ 100
    return total

def getProducto(ventas, nombreProducto):
    encontradoP = False
    x = 0
    while not encontradoP and x < len(ventas)-1:
        if nombreProducto == ventas[x][0]:
            encontradoP = True
            pos = x
        x += 1
    if x == len(ventas)-1:
        dar = []
    else:
        dar = ventas[pos]
    return dar




