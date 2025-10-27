
numero = float(input("Coloca un número para calcular la raíz cuadrada: "))

if numero < 0:
    print("No se puede calcular la raíz negativa.")
else:
    raiz = numero ** 0.5
    print(f"La raíz cuadrada de {numero} es: {raiz}")
