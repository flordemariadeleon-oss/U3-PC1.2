import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
# Diccionario para guardar el número de factura y su valor
facturas = {}

# Variables para llevar las cuentas del dinero
cobrado = 0
pendiente = 0

# Variable para controlar el menú de opciones
opcion = ''

# El programa se repite hasta que el usuario elija la 'T' de Terminar
while opcion != 'T':
    # Preguntar al usuario qué quiere hacer (.upper() cambia la letra a mayúscula)
    opcion = input('¿Quieres añadir factura (A), pagarla (P) o terminar (T)? ').upper()

    # Opciòn A: Añadir una nueva factura
    if opcion == 'A':
        numero_factura = input('Introduce el número de la factura: ')
        coste = float(input('Introduce el coste de la factura: '))

        # Guardar la factura en el diccionario
        facturas[numero_factura] = coste
        # Sumar el coste al dinero que está pendiente por cobrar
        pendiente += coste

    # Opciòn P: Pagar una factura existente
    elif opcion == 'P':
        numero_factura = input('Introduce el número de la factura a pagar: ')

        # .pop busca la factura, la borra del diccionario y nos dice cuánto valía
        coste = facturas.pop(numero_factura, 0)

        # Si el coste es mayor a 0 significa que la factura sí existía
        if coste > 0:
            cobrado += coste  # Sumar el dinero a lo que ya cobramos
            pendiente -= coste  # Restar el dinero de lo que nos deben
        else:
            print("Esa factura no existe.")

    # Mostrar los totales en la pantalla después de cada acción
    print('Recaudado:', cobrado)
    print('Pendiente de cobro:', pendiente)