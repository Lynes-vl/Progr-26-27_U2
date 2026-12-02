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
            print("<<Presentando resulatados agrupados>>")
print("Fin del programa")