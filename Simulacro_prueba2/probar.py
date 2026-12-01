def calculaClasificados(fase,todoD):
    match fase:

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
                for i in range(2):
                    for x in clasificadosP:
                        if x not in listos:
                            if  x > mayor:
                                mayor = x
                                ubi = pos
                        pos += 1
                    mayorAmenor.append(ubi)
                    listos.append(clasificadosP[mayor])

                for i in mayorAmenor:
                    print(f"El equipo {todoD[1][i][0]} con {todoD[1][i][1]} puntos")





calculaClasificados("semifinal",[[],[["PSOE","50"],["PP","100"],["Fran","10"],["Ana","0"]],[]])