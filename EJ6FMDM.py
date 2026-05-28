#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
# Se crea un diccionario vacio
persona = {}

# Se crea la variable tipo boleana
continuar = True

# Se crea el bucle while
while continuar:
    # Pide al usuario el dato a introducir
    clave = input('¿Qué dato quieres introducir? ')
    # Une a los datos
    valor = input(clave + ': ')
    # Inserta o actualiza el par clave-valor dentro de la estructura
    persona[clave] = valor
    # Imprime el estado actual del diccionario
    print(persona)
    # Realiza la pregunta al usuario para poder ver si se termina el bucle o continua
    continuar = input('¿Quieres añadir más información (Si/No)? ').strip().lower() == "si"