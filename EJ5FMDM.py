#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

#Se ingresan datos en el diccionario
curso = {'Matemáticas': 6, 'Física': 4, 'Química': 5,'Análisis de Sistemas': 10,'Tecnología': 10}

total_creditos = 0

for asignatura, creditos in curso.items():
    print(asignatura, 'tiene', creditos, 'créditos')
    total_creditos += creditos

print('Número total de créditos del curso:', total_creditos)