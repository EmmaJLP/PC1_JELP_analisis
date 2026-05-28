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

# generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# creamos una tupla, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800),("Teclado", 250), ("Mouse", 120), ("impresora", 7500), ("televisor", 12000),
             ("CPU", 250), ("audifonos", 120),("telefono S25", 6500), ("Televisor Sony", 20100))

#mostramos titulo del listado
print("😃 Lista de productos tecnologicos disponibles: ")

# recorremos la tupla principal con un ciclo
for productos, precio in productos:
    # Imprimimos cada producto con su precio formando
    print(f" - {productos}: Q{precio}")