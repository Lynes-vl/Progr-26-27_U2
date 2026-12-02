
sindicatos = ["CCOO","ccoo"]
votos = [120,95]


def agrupar_votos(sindicatos,votos):
    verifidadosN = []
    verifidadosV = []

    for pos in range(len(sindicatos)):
        if sindicatos[pos].upper() not in verifidadosN:
            verifidadosN.append(sindicatos[pos].upper())
            verifidadosV.append(votos[pos])

        else:
            for ci in range(len(verifidadosN)):
                if sindicatos[pos].upper() == verifidadosN[ci]:
                    repetidoP = ci
            verifidadosV[repetidoP] = verifidadosV[repetidoP] + votos[pos]
    return verifidadosN,verifidadosV




lista_sindicatos, lista_votos= agrupar_votos(sindicatos,votos)
for pos in range(len(lista_sindicatos)):
    print(f"{lista_sindicatos[pos]}: {lista_votos[pos]}")
total=0
for x in lista_votos:
    total += x
print(f"Total de votos: {total}")