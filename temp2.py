def temperatura1():
    print("1.celsius")
    print("2.fahrenheit")
    print("3.kelvin")
    print("4.salir")


def temperatura2():
    print("1.celsius")
    print("2.fahrenheit")
    print("3.kelvin")
    print("4.salir")


def cAf():
    numero = float(input("\ningrese temperatura: "))
    resul = (numero * 9/5) + 32
    print(f"la conversion de {numero}celsius a fahrenheit es {resul}f")


def main():
    while True:
        temperatura1()
        opcion = input("selecciona tu temperatura (1-4): ")

        temperatura2()
        opcion = input("seleccione temperatura a convertir(1-4): ") 


        if opcion == '1' '2':
            cAf()
        elif opcion == '4':
            print("hasta luego")
            break
        else:
            print("opcion no valida")
if __name__ == "__main__":
    main()



