#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
# Se crea un diccionario vacio
persona = {}

# Se inicializa el diccionario vacio
carrito_compra = {}

# Se define a la variable como buleana
continuar = True

# Se crea un bucle infinito hasta recibir el dato que lo para
while continuar:
    # Se ingresa el primer articulo que ira en el diccionario
    item = input('Introduce un artículo: ')
    # Hace el cambio de dato para poderlas operar luego
    precio = float(input('Introduce el precio de ' + item + ': '))

    # Registra el artículo y su respectivo costo
    carrito_compra[item] = precio

    # Verifica si el usuario desea romper el ciclo
    continuar = input('¿Quieres añadir artículos a la lista (Si/No)? ').strip().lower() == "si"

#  Registra la sumatoria total de la compra
coste = 0

# Titulo que indicara los precios y la lista
print('\nLista de la compra')

# Recorre el carrito de compra
for item, precio in carrito_compra.items():
    # Con esto simula la salida de datos tabular
    print(item, '\t', precio)

    # Suma el precio del artículo actual al costo total
    coste += precio

# Muestra la sumatoria total de la compra
print('Coste total:', coste)