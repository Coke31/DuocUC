while True:
    print("===Calculadora Basica===")
    opcion = int(
        input("1.Sumar \n 2.Restar \n 3.Multiplicar \n 4.Dividir \n 5.Salir"))
    if opcion == 5:
        print("Saliendo del programa")
        break
    num1 = int(input("Ingresar un numero"))
    num2 = int(input("Ingrese un segundo numero"))
    if opcion == 1:
        resultado = num1 + num2
        print(f"La suma de tus valores es :{resultado}")
    elif opcion == 2:
        resultado = num1 - num2
        print(f"La resta de tus valores es :{resultado}")
    elif opcion == 3:
        resultado = num1 * num2
        print(f"La multiplicacion de tus valores es :{resultado}")
    elif opcion == 4:
        try:
            resultado = num1 / num2
            print(f"La division de tus valores es :{resultado}")
        except ZeroDivisionError:
            print("Error, el numero 2 es igual o menor a 0")
