def calculaClasificados(fase,todoD):
    match fase:

        case "semifinal":
            if todoD[1] == []:
                print("""===================================
La Fase Semifinal no ha sido registrada en el sistema
===================================""")
            else:
                clasificadosP = []
                mirarP = []
                mirarD = []
                print("""===================================
Fase Semifinal
===================================""")
                for i in range(4):
                        mirarD.append(int(todoD[1][i][1]))
                        mirarP.append(i)
                for eliminar in range(2):
                    pos = 0
                    guardar = -1
                    for i in mirarD:
                        if i > guardar:
                            guardar = i
                            x = pos        
                        pos += 1
                    clasificadosP.append(mirarP[x])
                    mirarD.pop(x)
                    mirarP.pop(x)


                for i in clasificadosP:
                    print(f"El equipo {todoD[1][i][0]} con {todoD[1][i][1]} puntos")


calculaClasificados("semifinal",[[],[["PSOE","50"],["PP","100"],["Fran","10"],["Ana","0"]],[]])
#  /   [[],[["PSOE","50"],["PP","100"],["Fran","10"],["Ana","0"]],[]]