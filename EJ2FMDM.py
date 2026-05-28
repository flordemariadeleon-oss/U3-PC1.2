#FMDM
#Diccionario en Python
#Este codigo nos ayuda a ingresar un texto con color y con nuestro nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR :D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

# Solicitar datos al usuario
nombre = input("¿Cómo te llamas? ")
edad = input("¿Cuántos años tienes? ")
direccion = input("¿Cuál es tu dirección? ")
telefono = input("¿Cuál es tu número de teléfono? ")
clave = input("¿Cuál es tu clave de estudiante?")

# Guardar los datos en el diccionario de la persona
persona = {
    'nombre': nombre,
    'edad': edad,
    'direccion': direccion,
    'telefono': telefono,
    'clave': clave}

# Mostrar el mensaje formateado en pantalla
print(persona['nombre'], 'tiene', persona['edad'], 'años, vive en', persona['direccion'], ", su clave es: ",
persona["clave"], 'y su número de teléfono es', persona['telefono'])