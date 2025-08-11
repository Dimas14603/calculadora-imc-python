# Calculadora de Índice de Masa Corporal (IMC)

# Pedimos cuántas personas se evaluarán
while True:
    try:
        personas = int(input("personas: "))
        if personas > 0:
            break
        else:
            print("⚠ Ingresa un número mayor que 0")
    except ValueError:
        print("⚠ Ingresa un número válido")

# Ciclo para cada persona
while personas > 0:
    # Nombre
    while True:
        n = input("Su nombre por favor: ").strip()
        if n != "":
            break
        print("⚠ El nombre no puede estar vacío")

    # Edad
    while True:
        try:
            e = int(input("Su edad en años por favor: "))
            if e > 0:
                break
            else:
                print("⚠ La edad debe ser mayor que 0")
        except ValueError:
            print("⚠ Ingresa un número válido")

    # Estatura
    while True:
        try:
            est = float(input("Su altura en metros por favor: "))
            if est > 0:
                break
            else:
                print("⚠ La estatura debe ser mayor que 0")
        except ValueError:
            print("⚠ Ingresa un número válido")

    # Masa
    while True:
        try:
            m = float(input("Su masa en kilogramos por favor: "))
            if m > 0:
                break
            else:
                print("⚠ El peso debe ser mayor que 0")
        except ValueError:
            print("⚠ Ingresa un número válido")

    # Cálculo de IMC
    IMC = m / est**2

    # Mayor o menor de edad
    if e < 18:
        print("Usted es menor de edad")
    else:
        print("Usted es mayor de edad")

    # Mostrar IMC
    print(f"IMC: {IMC:.2f}")

    # Clasificación
    if IMC <= 15.99:
        print("Delgadez severa")
    elif IMC <= 16.99:
        print("Delgadez moderada")
    elif IMC <= 18.49:
        print("Delgadez leve")
    elif IMC <= 24.99:
        print("Normal")
    elif IMC <= 29.99:
        print("Sobrepeso")
    elif IMC <= 34.99:
        print("Obesidad leve")
    elif IMC <= 39.00:
        print("Obesidad media")
    else:
        print("Obesidad mórbida")

    # Reducir contador de personas
    personas -= 1
