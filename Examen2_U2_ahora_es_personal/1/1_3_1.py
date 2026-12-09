import biblioteca1
RECURSOS = ["informe.txt","web","backup"]
PERMISOS = [["r","w","-"],
            ["r","w","x"],
            ["r","-","-"]]


print(biblioteca1.calculaValorNumericoChmod(PERMISOS[0]))
print(biblioteca1.calculaValorNumericoChmod(PERMISOS[1]))
print(biblioteca1.calculaValorNumericoChmod(PERMISOS[2]))
print(biblioteca1.calculaValorNumericoChmod(["-","-","x"]))
