#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

frutas = {"Platano": 1.35, "Manzana": 0.8, "Pera": 0.85, "Naranja": 0.7}
fruta = input("¿Que fruta quieres?").title()
kg = float(input("¿Cuantos kilos?"))
if fruta in frutas:
    print(kg, "kilos de ", fruta, "vale Q.", frutas[fruta]*kg)
else:
    print("Lo siento, la fruta ", fruta, " no esta disponible")