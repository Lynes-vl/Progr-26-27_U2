import biblio
titulos = []
duraciones = []
option = ""

while option != "Z":

    option = biblio.menu()

    match option:

        case "A":

            titulo = input("Título: ")
            segundos = int(input("Segundos: "))

            if biblio.anadir(titulos,duraciones,titulo,segundos):
                print("Canción añadida.")

            else:
                print("Ya existe una canción con ese título.")

        case "B":
            minutos,segundos = biblio.duracion_total(duraciones)
            print(f"Duración total: {minutos} min {segundos} s")

