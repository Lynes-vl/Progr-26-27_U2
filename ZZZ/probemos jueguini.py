import main
playerContador = 0
botContador = 0
inGame = True
print("""=====!==================!=====
=======Ludopata=anónimo=======
=====!==================!=====""")


modo = main.menu()
match modo:
    case 1:
        while inGame:
            playerContador,botContador = main.tablero(playerContador,botContador)
            if playerContador >= 20 or botContador >= 20:
                inGame = False
                main.imprimir_datos(playerContador,botContador)
puntos = [playerContador,botContador]
name = ["Player","Bot"]
mayor = 0
if puntos[0] == puntos[1]:
    print("EMPATE")
else:
    if puntos[1] > puntos[mayor]:
        mayor = 1
    print(f"Fin, gana el {name[mayor]}")



