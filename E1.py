# JELP
# tuplas en python

from rich.console import Console

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("J E L P")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
titulo = pyfiglet.figlet_format("P e r n i l l o")
print(Fore.YELLOW + titulo + Style.RESET_ALL)

print(Fore.CYAN + "")

console = Console()

console.print("🐳 [bold cyan]Nombre:[/bold cyan] Jonathan Emanuel")
console.print("🐢 [green]Edad:[/green] 17")
console.print("🦈 [bold]Proceso completado[/bold]")

# creamos una tupla con los nombres de empleados autorizadas
empleados_autorizadas = ( "😥" "alessandra", "anderson", "oscar", "joshep", "waldemar", "fernando", "diego", "valentino", "daniel", "jonathan")

# mensaje de bienvenida al sistema
print("🦑  Verificacion de acceso al sistema")
# solicitamos el nombre del usuario
nombre = input(" 🐳 Ingrese su nombre: ")

# verificamos si el nombre esta dentgro de la tupla
if nombre in empleados_autorizadas:
    # Si esta, damos acceso
    print(f"📇 Acceso concidido a {nombre}")
else:
    # si no esta, denegamos acceso
    print("🌑 Acceso denegado. Usuario no autorizado.")