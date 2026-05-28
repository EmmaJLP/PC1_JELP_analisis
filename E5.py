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
# Tupla que contiene las opciones del menú como pares (código, descripción)
menu_soporte = (
("1", "😃Ver tickets abiertos"),
("2", "🦑 Registrar nuevo ticket"),
("3", "🐳 Cerrar ticket"),
("4", "🔶 Salir del sistema")
)
# Titulo del sistema
print("\n Menú de Soporte Tecnico")
# Mostramos cada opción usando un ciclo
for codigo, descripcion in menu_soporte:
    print(f"{codigo}. {descripcion}")
#Iniciamos un bucle para que el usuario interactue
while True:
    #Solicitamos una opcion
    opcion = input("Seleccione una opción (1-4): ")

    # Evaluamos cada opción usando condicionales
    if opcion == "1":
        print("📇 Mostrando tickets abiertos ... ")
    elif opcion == "2":
        print(" 🌑Iniciando registro de nuevo ticket ... ")
    elif opcion == "3":
        print("📇 Ticket cerrado correctamente.")
    elif opcion == "4":
        print("🌑 Saliendo del sistema. ¡Gracias!")
        break # Salimos del bucle
    else:
        print("❎ Opcion no valida, intente nuevamente")

