#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

#Definimos los valores en un diccionario
modenas = {"Euro": " €", "Dollar": "$","Yen": "¥", "Peso": "$", "Quetzal": "Q"}
#Pedimos al usuario que introduzca un valor
modena = input("Introduce una divisa: ")
#Determina si se encuentra o no
print(modenas.get(modena.title(),"La divisa no está. "))