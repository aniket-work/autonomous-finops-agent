from mock_cloud import MockAWS
from analyzer import ResourceAnalyzer
from reporter import FinOpsReporter
from rich.console import Console
from rich.progress import track
import time
import sys

def main():
    console = Console()
    
    # 1. Initialize Layers
    cloud = MockAWS()
    analyzer = ResourceAnalyzer()
    reporter = FinOpsReporter()

    console.print("[bold blue]🚀 Initializing Autonomous FinOps Agent...[/bold blue]")
    time.sleep(1)

    # 2. Discovery Phase
    console.print("[bold yellow]🔍 Scanning Cloud Environment (Mock AWS)...[/bold yellow]")
    
    with console.status("[bold green]Fetching EC2 Instances...[/bold green]"):
        instances = cloud.generate_instances(30)
        time.sleep(1.2) # Simulate API latency

    with console.status("[bold green]Fetching EBS Volumes...[/bold green]"):
        volumes = cloud.generate_volumes(25)
        time.sleep(0.8)

    with console.status("[bold green]Fetching RDS Snapshots...[/bold green]"):
        snapshots = cloud.generate_snapshots(20)
        time.sleep(0.9)

    console.print(f"✅ Discovered {len(instances)} Instances, {len(volumes)} Volumes, {len(snapshots)} Snapshots.\n")

    # 3. Analysis Phase
    console.print("[bold yellow]🧠 Analyzing for Cost Inefficiencies...[/bold yellow]")
    all_findings = []
    
    # Analyze EC2
    ec2_findings = analyzer.analyze_ec2(instances)
    all_findings.extend(ec2_findings)
    console.print(f"   ➤ Detected {len(ec2_findings)} idle EC2 instances.")
    time.sleep(0.5)

    # Analyze EBS
    ebs_findings = analyzer.analyze_ebs(volumes)
    all_findings.extend(ebs_findings)
    console.print(f"   ➤ Detected {len(ebs_findings)} unattached EBS volumes.")
    time.sleep(0.5)

    # Analyze Snapshots
    snap_findings = analyzer.analyze_snapshots(snapshots)
    all_findings.extend(snap_findings)
    console.print(f"   ➤ Detected {len(snap_findings)} aged snapshots.")
    time.sleep(0.5)

    print() # Spacer

    # 4. Reporting Phase
    reporter.print_terminal_report(all_findings)
    reporter.generate_json_report(all_findings)

    console.print("\n[bold blue]🤖 Autonomous Actions:[/bold blue]")
    if all_findings:
        console.print("[dim]Simulating remediation actions...[/dim]")
        for _ in track(range(len(all_findings)), description="Applying fixes..."):
            time.sleep(0.1)
        console.print("[bold green]✅ All actions executed successfully. Savings realized![/bold green]")
    else:
        console.print("[bold green]✅ No inefficiencies found. Environment is optimized![/bold green]")

if __name__ == "__main__":
    main()
