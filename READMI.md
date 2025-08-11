# 📊 Calculadora de Índice de Masa Corporal (IMC)

Este proyecto fue desarrollado como parte del bootcamp para reforzar el manejo de **variables**, **validaciones** y **operaciones matemáticas** en Python.

El programa solicita datos personales del usuario y calcula su **IMC** junto con la clasificación correspondiente.

---

## 🚀 ¿Cómo funciona el programa?
1. Se solicita al usuario:
   - Nombre
   - Edad
   - Estatura (en metros)
   - Peso (en kilogramos)
2. Se validan los datos:
   - Ningún campo puede quedar vacío.
   - Edad, peso y estatura deben ser **números positivos**.
3. Se calcula el IMC con la fórmula: 
   - IMC = Peso / (Estatura ** 2)
4. Se muestra el resultado y su clasificación según la tabla del ISSSTE.

---

## 💻 Ejecución
Para ejecutar el programa:
```bash
python calculadora_imc.py