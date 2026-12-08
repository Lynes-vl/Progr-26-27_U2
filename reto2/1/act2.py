import biblio
titulos = []
duraciones = []
option = ""

while option != "Z":
    option = biblio.menu()
    match option:
        case "A":
            titulo = input("Título de la canción: ")
            segundos = int(input("Segundos que dura la canción"))

            if biblio.anadir(titulos,duraciones,titulo,segundos):
                print("Canción añadida.")

            else:
                print("Ya existe una canción con ese título.")