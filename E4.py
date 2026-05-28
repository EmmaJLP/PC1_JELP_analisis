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
# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)
# Definimos tuplas con los nombres de empleados presentes por dia
Lunes = ("Oscar", "Gabriel", "Steven")
martes = ("Ana", "Sofia", "Josue")
miercoles = ("Carlos", "Anderson", "Miranda")
jueves = ("Ana", "Carlos", "Sofia")
viernes = ("alessandra", "ValeDwon", "Sofia")
# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n 🫡 Ingrese el nombre del empleado para")
# Inicializamos el contador de dias presente
presente = 0
# Verificamos si el empleado estuvo presente cada dia
if nombre in Lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1
#Mostramos cuantos dias asistio el empleado
print(f"{nombre} asistio {presente} dias esta semana.")