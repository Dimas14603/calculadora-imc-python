edad =int(input("¿Cuántos años tienes? "))

if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")

n1 = int(input("Primer numero: "))
n2 = int(input("Segundo numero: "))

if n1 > n2:
    print(f"{n1} es mayor que {n2}")
elif n1 < n2:
    print(f"{n2} es mayor que {n1}")
else:
    print("Ambos números son iguales. ")

respuesta = input("¿Te gusta el helado? (sí/no): ")
respuesta = respuesta.strip().lower()   # .strip() quita espacios, .lower() convierte a minúsculas

if respuesta == "si" or respuesta == "sí":
    print("¡A mí también me encanta! 🍦")
elif respuesta == "no":
    print("¡Oh no, te lo estás perdiendo! 😢")
else:
    print("Solo responde 'sí' o 'no', por favor.")

input("\nPresiona Enter para salir...")
