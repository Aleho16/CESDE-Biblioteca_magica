def calculadora():
    print("Calculadora básica")
    print("Operaciones disponibles:")
    print("1. Sumar (+)")
    print("2. Restar (-)")
    print("3. Multiplicar (*)")
    print("4. Dividir (/)")

    while True:
        operacion = input("Elige la operación (+, -, *, /) o 'q' para salir: ")

        if operacion == 'q':
            print("¡Hasta luego!")
            break

        if operacion not in ['+', '-', '*', '/']:
            print("Operación no válida, intenta de nuevo.")
            continue

        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Por favor, ingresa un número válido.")
            continue

        if operacion == '+':
            resultado = num1 + num2
        elif operacion == '-':
            resultado = num1 - num2
        elif operacion == '*':
            resultado = num1 * num2
        elif operacion == '/':
            if num2 == 0:
                print("Error: No se puede dividir entre cero.")
                continue
            resultado = num1 / num2

        print(f"Resultado: {resultado}\n")

if __name__ == "__main__":
    calculadora()
