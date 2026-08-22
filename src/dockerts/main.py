import os
import sys
import platform
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def is_docker() -> bool:
    """Detect if the application is running inside a Docker container."""
    # Check for .dockerenv file
    if os.path.exists('/.dockerenv'):
        return True
    # Check for docker/container in cgroup
    try:
        with open('/proc/self/cgroup', 'r') as f:
            for line in f:
                if 'docker' in line or 'containerd' in line or 'sandbox' in line:
                    return True
    except OSError:
        pass
    return False

def show_info():
    """Display environment details in a clean, styled terminal UI."""
    console.print(Panel(
        "[bold green]✨ Welcome to the Dockerts Python Project! ✨[/bold green]\n"
        "[dim]This is a simple buildable Python package designed to run locally or inside a Docker container.[/dim]",
        title="Dockerts App",
        border_style="cyan",
        expand=False
    ))
    
    docker_status = "[bold green]Yes (Inside Container)[/bold green]" if is_docker() else "[bold yellow]No (Host System)[/bold yellow]"
    
    table = Table(title="System Environment Details", show_header=True, header_style="bold magenta")
    table.add_column("Property", style="cyan", no_wrap=True)
    table.add_column("Value", style="white")
    
    table.add_row("Operating System", f"{platform.system()} {platform.release()}")
    table.add_row("Python Version", sys.version.split()[0])
    table.add_row("Running in Docker?", docker_status)
    table.add_row("Application Version", "0.1.0")
    
    console.print(table)

def main():
    parser = argparse.ArgumentParser(description="Dockerts Simple CLI Tool")
    parser.add_argument("--info", action="store_true", help="Display environment information")
    args = parser.parse_args()
    
    # Display the system information screen
    show_info()

if __name__ == "__main__":
    main()
