import json
from rich.console import Console
from rich.table import Table
from rich import box

class FinOpsReporter:
    def __init__(self):
        self.console = Console()

    def print_terminal_report(self, findings):
        table = Table(title="☁️  Autonomous FinOps Analysis Report ☁️", box=box.ROUNDED)

        table.add_column("Resource ID", style="cyan", no_wrap=True)
        table.add_column("Type", style="magenta")
        table.add_column("Issue", style="yellow")
        table.add_column("Recommendation", style="green")
        table.add_column("Est. Monthly Savings", justify="right", style="bold red")

        total_savings = 0.0

        for f in findings:
            savings = f["EstimatedSavings"]
            total_savings += savings
            table.add_row(
                f["ResourceId"],
                f["Type"],
                f["Issue"],
                f["Recommendation"],
                f"${savings:.2f}"
            )

        table.add_section()
        table.add_row("TOTAL POTENTIAL SAVINGS", "", "", "", f"${total_savings:.2f}", style="bold white on blue")
        
        self.console.print(table)
        return total_savings

    def generate_json_report(self, findings, filename="finops_report.json"):
        with open(filename, "w") as f:
            json.dump(findings, f, indent=4)
