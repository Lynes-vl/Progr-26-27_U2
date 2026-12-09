import biblioteca1
RECURSOS = ["informe.txt","web","backup"]
PERMISOS = [["r","w","-"],
            ["r","w","x"],
            ["r","-","-"]]

opcion = ""
while opcion != "exit":
    biblioteca1.muestraMenu()
    opcion = input().lower()
    match opcion:
        case "ls":
            print("Listado permisos")
            biblioteca1.ejecutaLs(PERMISOS,RECURSOS)
        case "num":
            print("Calculando valor numérico")
            biblioteca1.muestraValorNumerico(PERMISOS,RECURSOS)
        case "chmod":
            print("Cambiando permisos")
print("Fin del programa")