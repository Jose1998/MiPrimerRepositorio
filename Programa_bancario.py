# Diccionario para guardar las cuentas
cuentas = {}

def agregar_cuenta():
    nombre = input("Ingresa el nombre del titular: ")
    numero = input("Ingresa el número de cuenta: ")
    if numero in cuentas:
        print("¡Esa cuenta ya existe!")
    else:
        cuentas[numero] = {"nombre": nombre, "saldo": 0.0}
        print(f"Cuenta agregada para {nombre} con número {numero}.")

def modificar_saldo():
    numero = input("Ingresa el número de cuenta: ")
    if numero not in cuentas:
        print("¡Cuenta no encontrada!")
        return
    
    print(f"Saldo actual: {cuentas[numero]['saldo']}")
    try:
        cantidad = float(input("Ingresa la cantidad (usa número negativo para retirar): "))
        cuentas[numero]["saldo"] += cantidad
        print(f"Nuevo saldo: {cuentas[numero]['saldo']}")
    except ValueError:
        print("Cantidad inválida.")

def mostrar_resumen():
    if not cuentas:
        print("No hay cuentas registradas.")
    else:
        print("\nResumen de cuentas:")
        for numero, datos in cuentas.items():
            print(f"Número: {numero}, Titular: {datos['nombre']}, Saldo: {datos['saldo']}")
        print()

def menu():
    while True:
        print("\n--- Banco en Consola ---")
        print("1. Agregar cuenta")
        print("2. Modificar saldo (depositar o retirar)")
        print("3. Mostrar resumen de cuentas")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_cuenta()
        elif opcion == "2":
            modificar_saldo()
        elif opcion == "3":
            mostrar_resumen()
        elif opcion == "4":
            print("¡Gracias por usar el banco!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

# Iniciar el programa
menu()

