print ("=======================================")
print ("           MI CALCULADORA              ")
print  ("======================================")

while True:
    print("")
    print("¿Que operacion quieres realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. dividir")
    print("5. potencia")
    print("6. radicación")
    print("7. salir")
    print("--------------------------------")

    opcion = input("Elige una opción:")

    if opcion == "1":
        num1 = input("ingrese el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("ingrese el primer número: ")   
        num1 = int(num1)
        num2 = input("ingrese el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1 - num2)

    elif opcion == "3":
        num1 = input("ingrese el primer número: ")   
        num1 = int(num1)
        num2 = input("ingrese el segundo número: ")
        num2 = int(num2)
        print("El resultado de la multiplicación es:",num1 * num2)

    elif opcion == "4":
        num1 = input("ingrese el primer número: ")    
        num1 = int(num1)
        num2 = input("ingrese el segundo número: ")    
        num2 = int(num2)
        print("El resultado de la división es:", num1 / num2)

    elif opcion == "5":
        num1 = input("ingrese el primer número: ")    
        num1 = int(num1)
        num2 = input("ingrese el segundo número: ")    
        num2 = int(num2)    
        print("El resultado de la potencia es:",num1**num2)

    elif opcion == "6":
        num1 = input("ingrese el primer número: ")    
        num1 = int(num1)
        num2 = input("ingrese el segundo número: ")    
        num2 = int(num2)
        print("El resultado de la radicación es :",num1 **(1/num2))

    elif opcion == "7":
        print("¡Gracias por usar la calculadora!")
        break

    else:
        print("Opcion incorreta.Intenta nuevamente.")


    print ("====================================")    
    print("              !HASTA PRONTO¡")
    print("=====================================")



    


