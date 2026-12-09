import biblioteca1
RECURSOS = ["informe.txt","web","backup"]
p = [["r","w","-"],
            ["r","w","x"],
            ["r","-","-"]]

print(biblioteca1.modificaPermisos(p,0,5))
print(biblioteca1.modificaPermisos(p,1,6))
print(biblioteca1.modificaPermisos(p,2,0))