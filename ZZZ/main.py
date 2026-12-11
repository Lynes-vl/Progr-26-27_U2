import random
def imprimir_datos(playerContador,botContador):
    print(f"Tu:|{playerContador}|--------------------|{botContador}|:Bot")

def menu():
    modo = 0
    while modo < 1 or modo > 3:
        print(f"""
=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=\/=

            (1) Normal

            (2) No se

            (3) que poner

=/\=/\==/\=/\==/\=/\==/\=/\==/\=/\==/\=/\==/\=/\=""")
        modo = int(input("-------------------->"))
    return modo

def espacio():
    print("""







""")

def tablero(playerContador,botContador):
    elegido = ""
    tipos,mesa = tipos_en_mesa(tipo_aleatorio(),tipo_aleatorio(),tipo_aleatorio())
    while elegido != "1" and elegido != "2" and elegido != "3":
        espacio()
        print(f"""        

       Elije vaso 1 | 2 | 3

           _?__?__?_
          /         \ 
          
         {tipos}
""")
        imprimir_datos(playerContador,botContador)
        elegido = input()
    playerContador,botContador = contador_de_puntos(playerContador,botContador,mesa,int(elegido))
    return playerContador,botContador


def tipo_aleatorio():
    x = random.randint(1,2)
    match x:
        case 1:
            tipo = 1
        case 2:
            tipo = 5
    return tipo

def tipos_en_mesa(vaso1,vaso2,vaso3):
    lista = [vaso1,vaso2,vaso3]
    mostrar = ""
    for i in range(2,-1,-1):
        x = random.randint(0,i)
        mostrar += f"|{lista[x]}|  "
        lista.pop(x)
    return mostrar,[vaso1,vaso2,vaso3]

def contador_de_puntos(playerContador,botContador,mesa,elegido):
    elegido = elegido - 1
    vasoP = mesa[elegido]
    mesa.pop(elegido)
    
    bot = random.randint(0,1)
    vasoB = mesa[bot]

    playerContador += vasoP
    botContador += vasoB

    return playerContador,botContador

