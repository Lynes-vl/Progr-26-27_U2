import bibl

todoD = [[],[],[]]

opcion = bibl.menu()
while opcion != "S":
    match opcion:
        case "R":
            todoD = bibl.registroPuntuaciones(bibl.pedir_f(),todoD)
        case "L":
            bibl.listarPuntuacionesEquipo(bibl.pedir_f(),todoD)
        case "C":
            bibl.calculaClasificados(bibl.pedir_f(),todoD)
    opcion = bibl.menu()
print("FIN")