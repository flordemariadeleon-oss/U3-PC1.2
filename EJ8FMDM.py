#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
# Crear un diccionario vacío para guardar las palabras
diccionario = {}
# Pedir al usuario las palabras y sus traducciones
palabras = input("Introduce palabras en formato 'espanol:ingles' separadas por comas: ")
# Separar el texto por cada coma para revisar los pares de palabras
for i in palabras.split(','):
    # Separar la palabra en español de su traducción usando los dos puntos
    clave, valor = i.split(':')
    # Guardar en el diccionario (quitando espacios de más con .strip())
    diccionario[clave.strip()] = valor.strip()
# Pedir la frase completa que se quiere traducir
frase = input('Introduce una frase en español: ')
# Separar la frase en palabras sueltas para traducirlas una por una
for i in frase.split():
    # Si la palabra está en nuestro diccionario, imprimir su traducción
    if i in diccionario:
        print(diccionario[i], end=' ')
    # Si no está en el diccionario, imprimir la palabra original
    else:
        print(i, end=' ')
print()