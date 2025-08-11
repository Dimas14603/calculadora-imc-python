nombre = input("¿Cómo te llamas?   ")
print(f"Hola {nombre}, ¡ni te imaginas qué tanto te quiere la persona que está en tu cama! ❤️")

resp = input("¿Tú lo quieres? (si/no):   ").strip().lower()

if resp in ("si", "sí", "s"):
    print("Él te adora ❤️")
elif resp in ("no", "n"):
    print("¡Cómo le mientes a esos ojazos cafés! 😏")
else:
    print("Responde solo 'si' o 'no', porfa.")

input("\nPulsa Enter para salir...")