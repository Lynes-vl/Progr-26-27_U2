import prueba_libreria
import biblioteca
import random




def invertir_cadena(cadena):
    resultado = ""
    for letra in cadena:
        resultado = f"{letra}" + " " + f"{resultado}"
    return resultado
print(invertir_cadena([1,2,5.76,"pepe"]))
