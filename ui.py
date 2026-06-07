from rich.console import Console
from rich.panel import Panel
import pyfiglet
from rich.table import Table



console = Console()
def print_banner():
    banner = pyfiglet.figlet_format("Adaptive decypher", font="big")
    console.print(Panel(banner))

def print_results(results):
    table = Table(title='Results')
    table.add_column("Method", style='cyan')
    table.add_column("Status")
    table.add_column('Result', style='green')
    for method, value in results.items():
        table.add_row(method, "Found" if value else "Not found", value if value else "-")
    console.print(table)
