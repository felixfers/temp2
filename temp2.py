def mostrar_menu():
    print("\nSistema de Conversión de Temperaturas")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")
    print("4. Salir")

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def celsius_a_kelvin(celsius):
    return celsius + 273.15

def kelvin_a_celsius(kelvin):
    return kelvin - 273.15

def fahrenheit_a_kelvin(fahrenheit):
    celsius = fahrenheit_a_celsius(fahrenheit)
    return celsius_a_kelvin(celsius)

def kelvin_a_fahrenheit(kelvin):
    celsius = kelvin_a_celsius(kelvin)
    return celsius_a_fahrenheit(celsius)

def main():
    while True:
        mostrar_menu()
        opcion_origen = input("\nSelecciona la temperatura de origen (1-4): ")
        
        if opcion_origen == '4':
            print("¡Hasta luego!")
            break
        
        if opcion_origen not in ['1', '2', '3']:
            print("Opción no válida. Intenta nuevamente.")
            continue
        
        mostrar_menu()
        opcion_destino = input("Selecciona la temperatura de destino (1-4): ")
        
        if opcion_destino == '4':
            print("¡Hasta luego!")
            break
        
        if opcion_destino not in ['1', '2', '3']:
            print("Opción no válida. Intenta nuevamente.")
            continue
        
        # Verificar que no sea la misma unidad
        if opcion_origen == opcion_destino:
            print("Error: No puedes convertir a la misma unidad.")
            continue
        
        try:
            temperatura = float(input("\nIngrese la temperatura: "))
        except ValueError:
            print("Error: Debes ingresar un número válido.")
            continue
        
        # Realizar la conversión según las opciones seleccionadas
        conversiones = {
            ('1', '2'): celsius_a_fahrenheit,    # Celsius a Fahrenheit
            ('1', '3'): celsius_a_kelvin,        # Celsius a Kelvin
            ('2', '1'): fahrenheit_a_celsius,    # Fahrenheit a Celsius
            ('2', '3'): fahrenheit_a_kelvin,     # Fahrenheit a Kelvin
            ('3', '1'): kelvin_a_celsius,        # Kelvin a Celsius
            ('3', '2'): kelvin_a_fahrenheit      # Kelvin a Fahrenheit
        }
        
        clave = (opcion_origen, opcion_destino)
        if clave in conversiones:
            resultado = conversiones[clave](temperatura)
            
            # Nombres de las unidades para mostrar
            unidades = {'1': 'Celsius', '2': 'Fahrenheit', '3': 'Kelvin'}
            unidad_origen = unidades[opcion_origen]
            unidad_destino = unidades[opcion_destino]
            
            print(f"\n{temperatura}° {unidad_origen} = {resultado:.2f}° {unidad_destino}")
        else:
            print("Conversión no implementada.")

if __name__ == "__main__":
    main()