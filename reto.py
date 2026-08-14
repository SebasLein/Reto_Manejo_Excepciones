def dividir_numeros():
    try:
        numero1 = input("Introduce el primer número: ")
        numero2 = input("Introduce el segundo número: ")

        numero1 = int(numero1)
        numero2 = int(numero2)

        resultado = numero1 / numero2

        return resultado

    except ValueError:
        print("Error: Debes introducir un número válido")

    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero")

    finally:
        print("Operación finalizada")


resultado = dividir_numeros()

if resultado is not None:
    print(f"Resultado de la división: {resultado}")