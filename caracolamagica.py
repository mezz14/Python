import random
print("Bienvenido a la CARACOLA MAGICA. OBEDECE A LA MORSA.")


while True:
    menu = input("Quieres hacer una pregunta a la CARACOLA MAGICA (s/n) \n")
    if menu.lower() == "s":
        print("Haz tu pregunta a la poderosisima CARACOLA MAGICA. ")
        input("Escribe tu pregunta-> ")
        respuestas = {
                1:"No",
                2:"Si",
                3: "Puede ser",
                4:"No mames ni de pedo",
                5:"Ahuevo que si"
                    }
    
        numeroaletorio = random.randint(1,5)
        print("La CARACOLA MAGICA HA HABLADO-> ", respuestas[numeroaletorio])
    elif menu.lower() == "n":
        break
    else:
        print("No seas pendejo aprende a leer.")
        continue



  
    

