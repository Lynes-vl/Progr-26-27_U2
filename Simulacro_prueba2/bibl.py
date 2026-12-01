def menu():
    validos = ["R","L","C","S"]
    print("""
R) Registrar puntuaciones de equipo
L) Listar equipos y su puntuación por fase
C) Clasificados por fase
S) Salir""")
    x = input().upper()
    while x not in validos:
        print("""Opción incorrecta

R) Registrar puntuaciones de equipo
L) Listar equipos y su puntuación por fase
C) Clasificados por fase
S) Salir""")
        x = input().upper()

    return x

def pedir_f():
    validos = ["inicial","semifinal","final"]
    x = ""
    while x not in validos:
        x = input("Introduce la fase (inicial/semifinal/final): ").lower()

    return x

def registroPuntuaciones(fase,todoD):
    match fase:
        case "inicial":
            todoD[0] = []
            for i in range(1,9):
                todoD[0].append(input(f"Introduce los datos del equipo en el formato \"nombre de equipo:puntuación obtenida\" ({i}/8): ").split(":"))

        case "semifinal":
            todoD[1] = []
            for i in range(1,5):
                todoD[1].append(input(f"Introduce los datos del equipo en el formato \"nombre de equipo:puntuación obtenida\" ({i}/4): ").split(":"))

        case "final":
            todoD[2] = []
            for i in range(1,3):
                todoD[2].append(input(f"Introduce los datos del equipo en el formato \"nombre de equipo:puntuación obtenida\" ({i}/2): ").split(":"))

    print("""===========================================
Datos registrados correctamente
===========================================""")

    return todoD

def listarPuntuacionesEquipo(fase,todoD):
    match fase:
        case "inicial":
            if todoD[0] == []:
                print("""===================================
La Fase Inicial no ha sido registrada en el sistema
===================================""")
            else:
                print("""===================================
Fase Inicial
===================================""")
                for i in range(8):
                    print(f"El equipo {todoD[0][i][0]} ha obtenido {todoD[0][i][1]} puntos")

        case "semifinal":
            if todoD[1] == []:
                print("""===================================
La Fase Semifinal no ha sido registrada en el sistema
===================================""")
            else:
                print("""===================================
Fase Semifinal
===================================""")
                for i in range(4):
                    print(f"El equipo {todoD[1][i][0]} ha obtenido {todoD[1][i][1]} puntos")

        case "final":
            if todoD[2] == []:
                print("""===================================
La Fase Final no ha sido registrada en el sistema
===================================""")
            else:
                print("""===================================
Fase Final
===================================""")
                for i in range(2):
                    print(f"El equipo {todoD[2][i][0]} ha obtenido {todoD[2][i][1]} puntos")

def calculaClasificados(fase,todoD):
    match fase:
        case "inicial":
            if todoD[0] == []:
                print("""===================================
La Fase Inicial no ha sido registrada en el sistema
===================================""")
            else:
                pos = 0
                clasificadosP = []

                print("""===================================
Clasificados en Fase Inicial
===================================""")
                for i in range(4):
                    restantesD = []
                    guardar = -1
                    for i in range(8):
                        if i not in clasificadosP:
                            restantesD.append(int(todoD[0][i][1]))

                    for i in restantesD:
                        if i > guardar:
                            guardar = i
                            x = pos        
                        pos += 1
                    clasificadosP.append(x)


                mayorAmenor = []
                listos = []
                pos = 0
                mayor = 0
                for i in range(4):
                    for x in clasificadosP:
                        if x not in listos:
                            if  x > mayor:
                                mayor = x
                        pos += 1
                    mayorAmenor.append(pos)
                    listos.append(clasificadosP[pos])

                for i in mayorAmenor:
                    print(f"El equipo {todoD[0][i][0]} con {todoD[0][i][1]} puntos")


        case "semifinal":
            if todoD[1] == []:
                print("""===================================
La Fase Semifinal no ha sido registrada en el sistema
===================================""")
            else:
                pos = 0
                clasificadosP = []

                print("""===================================
Fase Semifinal
===================================""")
                for i in range(2):
                    restantesD = []
                    guardar = -1
                    for i in range(4):
                        if i not in clasificadosP:
                            restantesD.append(int(todoD[1][i][1]))

                    for i in restantesD:
                        if i > guardar:
                            guardar = i
                            x = pos        
                        pos += 1
                    clasificadosP.append(x)

                mayorAmenor = []
                listos = []
                pos = 0
                mayor = 0
                for i in range(4):
                    for x in clasificadosP:
                        if x not in listos:
                            if  x > mayor:
                                mayor = x
                        pos += 1
                    mayorAmenor.append(pos)
                    listos.append(clasificadosP[pos])

                for i in mayorAmenor:
                    print(f"El equipo {todoD[1][i][0]} con {todoD[1][i][1]} puntos")


        case "final":
            if todoD[2] == []:
                print("""===================================
La Fase Final no ha sido registrada en el sistema
===================================""")
            else:
                print("""===================================
Fase Final
===================================""")
                
                if todoD[2][0][1] > todoD[2][1][1]:
                    print(f"El equipo {todoD[2][0][0]} con {todoD[2][0][1]} puntos")
                else:
                    print(f"El equipo {todoD[2][1][0]} con {todoD[2][1][1]} puntos")
                    
