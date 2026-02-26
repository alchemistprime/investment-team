#!/usr/bin/env python3
"""
Interactive CLI
---------------

Chat with any agent, team, or workflow from the command line.

Usage:
    python scripts/cli.py                          # Default: short research team
    python scripts/cli.py --agent market-analyst
    python scripts/cli.py --agent short-thesis-analyst
    python scripts/cli.py --team coordinate-team
    python scripts/cli.py --team short-research-team
    python scripts/cli.py --workflow investment-workflow
    python scripts/cli.py --workflow short-research-workflow
"""

import argparse
import sys

AGENTS = {
    "market-analyst": ("agents.market_analyst", "market_analyst"),
    "financial-analyst": ("agents.financial_analyst", "financial_analyst"),
    "technical-analyst": ("agents.technical_analyst", "technical_analyst"),
    "risk-officer": ("agents.risk_officer", "risk_officer"),
    "short-thesis-analyst": ("agents.short_thesis_analyst", "short_thesis_analyst"),
    "knowledge-agent": ("agents.knowledge_agent", "knowledge_agent"),
    "memo-writer": ("agents.memo_writer", "memo_writer"),
    "committee-chair": ("agents.committee_chair", "committee_chair"),
}

TEAMS = {
    "coordinate-team": ("teams.coordinate_team", "coordinate_team"),
    "route-team": ("teams.route_team", "route_team"),
    "broadcast-team": ("teams.broadcast_team", "broadcast_team"),
    "task-team": ("teams.task_team", "task_team"),
    "short-research-team": ("teams.short_research_team", "short_research_team"),
}

WORKFLOWS = {
    "investment-workflow": ("workflows.investment_workflow", "investment_workflow"),
    "short-research-workflow": ("workflows.short_research_workflow", "short_research_workflow"),
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Interactive CLI for the Investment Team")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--agent", choices=list(AGENTS.keys()), help="Chat with a specific agent")
    group.add_argument("--team", choices=list(TEAMS.keys()), help="Chat with a specific team")
    group.add_argument("--workflow", choices=list(WORKFLOWS.keys()), help="Run a specific workflow")
    parser.add_argument("--list", action="store_true", help="List all available agents, teams, and workflows")
    args = parser.parse_args()

    if args.list:
        print("\nAgents:")
        for name in AGENTS:
            print(f"  {name}")
        print("\nTeams:")
        for name in TEAMS:
            print(f"  {name}")
        print("\nWorkflows:")
        for name in WORKFLOWS:
            print(f"  {name}")
        print()
        sys.exit(0)

    # Determine what to run
    if args.agent:
        module_path, attr_name = AGENTS[args.agent]
        label = f"Agent: {args.agent}"
    elif args.team:
        module_path, attr_name = TEAMS[args.team]
        label = f"Team: {args.team}"
    elif args.workflow:
        module_path, attr_name = WORKFLOWS[args.workflow]
        label = f"Workflow: {args.workflow}"
    else:
        # Default to short research team
        module_path, attr_name = TEAMS["short-research-team"]
        label = "Team: short-research-team (default)"

    print(f"\nStarting {label}")
    print("Type 'exit' or 'quit' to stop.\n")

    # Dynamic import
    import importlib

    module = importlib.import_module(module_path)
    instance = getattr(module, attr_name)

    # Launch interactive CLI
    instance.cli_app(stream=True, markdown=True)


if __name__ == "__main__":
    main()
