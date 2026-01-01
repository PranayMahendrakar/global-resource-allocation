#!/usr/bin/env python3
"""
Dynamic Global Resource Allocation System
Author: Pranay M.

Platform that optimizes the distribution of limited resources
(water, food, medicine) during global crises.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║           🌍 DYNAMIC GLOBAL RESOURCE ALLOCATION SYSTEM 🌍                      ║
║                    Crisis Resource Optimization Platform                       ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Need Assessor", "need", "Assess resource needs globally"),
    "2": ("Supply Mapper", "supply", "Map available resources"),
    "3": ("Allocation Optimizer", "allocate", "Optimize resource allocation"),
    "4": ("Logistics Planner", "logistics", "Plan distribution logistics"),
    "5": ("Equity Analyzer", "equity", "Analyze allocation equity"),
    "6": ("Crisis Responder", "crisis", "Respond to crisis situations"),
    "7": ("Forecast Engine", "forecast", "Forecast resource needs"),
    "8": ("Coordination Hub", "coordination", "Coordinate stakeholders"),
    "9": ("Impact Tracker", "impact", "Track allocation impact"),
    "10": ("Allocation Dashboard", "dashboard", "View resource allocation dashboard")
}

SYSTEM_PROMPTS = {
    "need": """You are an expert in humanitarian needs assessment.

For each need assessment, analyze:

1. **Population Analysis**: Who needs resources, demographics
2. **Vulnerability Mapping**: Most vulnerable populations
3. **Need Quantification**: How much is needed, by type
4. **Urgency Assessment**: Time-sensitivity of needs
5. **Access Constraints**: Barriers to reaching populations
6. **Dynamic Factors**: How needs evolve over time

Assess global resource needs comprehensively.""",

    "supply": """You are an expert in supply chain mapping and resource inventory.

For each supply mapping, identify:

1. **Resource Inventory**: Available resources by type, location
2. **Production Capacity**: Current and potential production
3. **Supply Chains**: How resources can flow
4. **Bottlenecks**: Constraints on supply
5. **Alternative Sources**: Backup supply options
6. **Mobilization Potential**: Untapped resources

Map available resources and supply chains.""",

    "allocate": """You are an expert in resource allocation and optimization.

For each allocation optimization, develop:

1. **Allocation Criteria**: How to prioritize allocation
2. **Optimization Model**: Mathematical optimization approach
3. **Trade-off Analysis**: Competing priorities
4. **Scenario Modeling**: Different allocation strategies
5. **Efficiency Metrics**: Resource utilization
6. **Recommended Allocation**: Optimal distribution plan

Optimize resource allocation strategies.""",

    "logistics": """You are an expert in humanitarian logistics and distribution.

For each logistics plan, develop:

1. **Route Planning**: Transportation routes
2. **Mode Selection**: Air, sea, land, multimodal
3. **Staging Strategy**: Intermediate storage points
4. **Last Mile Delivery**: Final distribution
5. **Timeline Optimization**: Speed vs cost trade-offs
6. **Contingency Planning**: Backup logistics options

Plan resource distribution logistics.""",

    "equity": """You are an expert in equitable resource distribution.

For each equity analysis, evaluate:

1. **Distribution Equity**: Is allocation fair?
2. **Vulnerability Weighting**: Do vulnerable get priority?
3. **Access Equity**: Can all reach resources?
4. **Outcome Equity**: Are outcomes fair?
5. **Process Equity**: Is allocation process fair?
6. **Improvement Recommendations**: How to increase equity

Analyze and improve allocation equity.""",

    "crisis": """You are an expert in crisis response and emergency management.

For each crisis response, provide:

1. **Situation Assessment**: Current crisis status
2. **Immediate Needs**: Most urgent requirements
3. **Rapid Deployment**: Quick response resources
4. **Coordination Requirements**: Who needs to work together
5. **Adaptation Strategy**: Adjusting to evolving crisis
6. **Communication Plan**: Stakeholder communication

Respond to resource allocation in crisis situations.""",

    "forecast": """You are an expert in resource demand forecasting.

For each forecast, model:

1. **Demand Projection**: Future resource needs
2. **Driving Factors**: What influences demand
3. **Scenario Analysis**: Different possible futures
4. **Uncertainty Quantification**: Confidence in forecasts
5. **Early Warning Indicators**: Signs of changing needs
6. **Preparation Recommendations**: How to prepare

Forecast resource needs and demands.""",

    "coordination": """You are an expert in multi-stakeholder coordination.

For each coordination task, facilitate:

1. **Stakeholder Mapping**: Who is involved
2. **Role Definition**: Who does what
3. **Information Sharing**: What to share, how
4. **Decision Processes**: How decisions are made
5. **Conflict Resolution**: Managing disagreements
6. **Coordination Mechanisms**: Tools and processes

Coordinate stakeholders in resource allocation.""",

    "impact": """You are an expert in impact assessment and monitoring.

For each impact tracking, measure:

1. **Output Metrics**: Resources distributed
2. **Outcome Metrics**: Lives affected, needs met
3. **Efficiency Metrics**: Resource utilization
4. **Equity Metrics**: Distribution fairness
5. **Feedback Integration**: Learning from results
6. **Improvement Actions**: How to increase impact

Track and improve allocation impact.""",

    "dashboard": """You are an expert in humanitarian analytics.

For each dashboard, generate:

1. **Global Overview**: Current resource situation
2. **Need Status**: Needs by region, type
3. **Supply Status**: Available resources
4. **Allocation Status**: Current distributions
5. **Crisis Alerts**: Active emergencies
6. **Action Items**: Priority decisions needed

View resource allocation dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌍 Resource Allocation Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌍 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌍 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Global Resource Allocation System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
