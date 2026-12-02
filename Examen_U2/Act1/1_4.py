import biblio_1
opcion = 0
sindicatos = []
votos = []

while opcion > -1:
    biblio_1.mostrar_menu()
    opcion = int(input())

    match opcion:
        case 1:
            biblio_1.registrar_votos(sindicatos,votos)
        case 2:
            ganadorN,ganadorV = biblio_1.mas_votado(sindicatos,votos)
            print(f"Sindicato más votado: {ganadorN} ({ganadorV} votos)")
        case 3:
            lista_sindicatos, lista_votos= biblio_1.agrupar_votos(sindicatos,votos)
            for pos in range(len(lista_sindicatos)):
                print(f"{lista_sindicatos[pos]}: {lista_votos[pos]}")
            total=0
            for x in lista_votos:
                total += x
            print(f"Total de votos: {total}")

print("Fin del programa")