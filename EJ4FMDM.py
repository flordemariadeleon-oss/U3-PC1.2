#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

#Se añaden los valores al diccionario
meses = {1: 'enero', 2: 'febrero', 3: 'marzo', 4: 'abril', 5: 'mayo', 6: 'junio', 7: 'julio', 8: 'agosto',
9: 'septiembre', 10: 'octubre', 11: 'noviembre', 12: 'diciembre' }

#Se piden datos al usuario
fecha = input("Introduce una fecha en formato dd/mm/aaaa: ")
fecha_split = fecha.split("/")

# Convertimos el mes a entero para usarlo como clave en el diccionario
dia = fecha_split[0]
mes_numero = int(fecha_split[1])
anio = fecha_split[2]

print(dia, 'de', meses[mes_numero], "de", anio)