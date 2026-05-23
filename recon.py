import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.status import Status
from core.parser import extract_connections

console = Console()

def main():
    # Banner display
    console.print(Panel.fit(
        "[bold cyan]🕸️  Web Connection Spider Recon 🕸️[/bold cyan]\n"
        "[dim]Analyze who a website connects to behind the scenes[/dim]",
        border_style="blue"
    ))

    # Argparse configuration
    parser = argparse.ArgumentParser(description="Web Dependency & Connection Mapper CLI")
    parser.add_argument("-u", "--url", required=True, help="Target URL to scan (e.g., https://google.com)")
    args = parser.parse_args()

    target_url = args.url
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url

    # Console Spinner while scraping
    with Status(f"[bold yellow]Scanning connections for {target_url}...[/bold yellow]", spinner="dots"):
        data, error = extract_connections(target_url)

    if error:
        console.print(f"[bold red]❌ {error}[/bold red]")
        return

    # Display results in a Beautiful Table
    table = Table(title=f"\nRecon Results for {target_url}", border_style="bold magenta")
    table.add_column("Connection Type", style="cyan", width=25)
    table.add_column("Connected External Domains", style="green")

    has_data = False
    for conn_type, domains in data.items():
        if domains:
            has_data = True
            # Saare domains ko comma-separated string me convert karke clean display dena
            domains_str = ", ".join(sorted(domains))
            table.add_row(conn_type, domains_str)
            table.add_section() # Har row ke baad partition line

    if has_data:
        console.print(table)
        console.print(f"\n[bold green]✔ Scan completed successfully![/bold green]")
    else:
        console.print("[yellow]⚠ Scan completed, but no external connections were found.[/yellow]")

if __name__ == "__main__":
    main()