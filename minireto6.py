animal = input("¿Que te gusta mas, gatos o perros?: ")
animal = animal.strip().lower()

if animal == "gatos":
    print("¡Los gatos son muy elegantes! 🐱")
elif animal == "perros":
    print("¡Los perros son muy fieles! 🐶")
else:
    print("Ambos son excelentes animales... ")

comida = input("¿Cuál es tu comida favorita?: ")
comida = comida.strip().lower()

if comida == "pizza":
    print("¡A todos les gusta la pizza! 🍕")
elif comida == "hamburguesa":
    print("¡Una hamburguesa siempre cae bien! 🍔")
else:
    print("Hmm... no conozco mucho esa comida 😅")

