#!/usr/bin/env python3
"""DepGuard AI — CLI entrypoint."""

from __future__ import annotations
import os
import sys
sys.dont_write_bytecode = True
from pathlib import Path

# ── Bootstrap: ensure the depguard project root is always on sys.path ────────
# This guarantees `from llm import ...`, `from core import ...` etc. always
# resolve to THIS project's local packages — regardless of how the script is
# invoked (python main.py / python -m main / installed entry-point).
_PROJECT_ROOT = Path(__file__).resolve().parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))
# ─────────────────────────────────────────────────────────────────────────────

from datetime import datetime
from typing import Optional

import click
import yaml
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

LOGO = """
██████╗ ███████╗██████╗  ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗     █████╗ ██╗
██╔══██╗██╔════╝██╔══██╗██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗   ██╔══██╗██║
██║  ██║█████╗  ██████╔╝██║  ███╗██║   ██║███████║██████╔╝██║  ██║   ███████║██║
██║  ██║██╔══╝  ██╔═══╝ ██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║   ██╔══██║██║
██████╔╝███████╗██║     ╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝   ██║  ██║██║
╚═════╝ ╚══════╝╚═╝      ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝    ╚═╝  ╚═╝╚═╝
"""


def _load_config(config_path: str) -> dict:
    with open(config_path) as f:
        return yaml.safe_load(f)


def _get_output_path(output: Optional[str], package_hint: str = "") -> str:
    if output:
        return output
    reports_dir = Path("./reports")
    reports_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = package_hint.replace("/", "_").replace(" ", "_") or "analysis"
    return str(reports_dir / f"depguard_{slug}_{timestamp}.md")


@click.group()
@click.version_option(version="1.0.0", prog_name="depguard")
def cli():
    """DepGuard AI — AI-powered dependency security & compatibility analyzer."""
    pass


@cli.command("analyze")
@click.argument("input_file", type=click.Path(exists=True))
@click.option("--config", "-c", default="config.yaml", show_default=True, help="Path to config.yaml")
@click.option("--output", "-o", default=None, help="Output Markdown report path")
@click.option("--verbose", "-v", is_flag=True, help="Show detailed per-step output")
@click.option("--provider", "-p", default=None, help="Override LLM provider (ollama/lmstudio/claude/llamacpp)")
def analyze_cmd(input_file: str, config: str, output: Optional[str], verbose: bool, provider: Optional[str]):
    """Analyze dependency upgrades from a TXT file.

    \b
    FILE FORMAT (one per line):
      package_name  old_version  new_version
      requests      2.28.0       2.31.0
      flask         2.3.0        3.0.0
    """
    console.print(Panel(Text(LOGO, style="bold cyan"), border_style="cyan", padding=0))
    console.print(f"[bold green]▶ Analyzing:[/bold green] {input_file}\n")

    cfg = _load_config(config)
    if provider:
        cfg.setdefault("llm", {})["provider"] = provider

    from core.parser import parse_txt_file
    from core.pipeline import run_pipeline
    from llm import create_provider

    upgrades = parse_txt_file(input_file)
    if not upgrades:
        console.print("[red]No valid dependency upgrades found in input file.[/red]")
        sys.exit(1)

    console.print(f"[bold]Found {len(upgrades)} package upgrade(s) to analyze.[/bold]\n")

    llm_provider = create_provider(cfg.get("llm", {}))
    output_path = _get_output_path(output, Path(input_file).stem)

    analyses, report = run_pipeline(
        upgrades,
        llm_provider,
        output_path=output_path,
        verbose=verbose,
    )

    console.print(f"\n[bold green]✅ Report saved to:[/bold green] {output_path}")
    _print_summary(analyses)


@cli.command("diff")
@click.argument("diff_file", type=click.Path(exists=True))
@click.option("--config", "-c", default="config.yaml", show_default=True, help="Path to config.yaml")
@click.option("--output", "-o", default=None, help="Output Markdown report path")
@click.option("--verbose", "-v", is_flag=True, help="Show detailed per-step output")
@click.option("--provider", "-p", default=None, help="Override LLM provider")
def diff_cmd(diff_file: str, config: str, output: Optional[str], verbose: bool, provider: Optional[str]):
    """Analyze a raw unified diff file (pom.xml, requirements.txt, package.json, build.gradle).

    \b
    EXAMPLES:
      git diff HEAD~1 HEAD -- pom.xml > my_changes.diff
      python main.py diff my_changes.diff
    """
    console.print(Panel(Text(LOGO, style="bold cyan"), border_style="cyan", padding=0))
    console.print(f"[bold green]\u25b6 Parsing diff:[/bold green] {diff_file}\n")

    cfg = _load_config(config)
    if provider:
        cfg.setdefault("llm", {})["provider"] = provider

    from core.parser import parse_diff_file
    from core.pipeline import run_pipeline
    from llm import create_provider

    upgrades = parse_diff_file(diff_file)
    if not upgrades:
        console.print("[yellow]No dependency version changes detected in diff.[/yellow]")
        console.print("Supported files: pom.xml, build.gradle, requirements*.txt, pyproject.toml, package.json")
        sys.exit(0)

    console.print(f"[bold]Found {len(upgrades)} dependency change(s):[/bold]")
    for u in upgrades:
        console.print(f"  \u2022 [cyan]{u.package}[/cyan]  {u.old_version} \u2192 [green]{u.new_version}[/green]  ([dim]{u.ecosystem}[/dim])")
    console.print()

    llm_provider = create_provider(cfg.get("llm", {}))
    output_path = _get_output_path(output, Path(diff_file).stem)

    analyses, report = run_pipeline(
        upgrades,
        llm_provider,
        output_path=output_path,
        verbose=verbose,
    )

    console.print(f"\n[bold green]\u2705 Report saved to:[/bold green] {output_path}")
    _print_summary(analyses)



@cli.command("pr")
@click.argument("pr_ref")
@click.option("--repo", "-r", default=None, help="GitHub repo (owner/name) — required if pr_ref is a number")
@click.option("--config", "-c", default="config.yaml", show_default=True)
@click.option("--output", "-o", default=None, help="Output Markdown report path")
@click.option("--verbose", "-v", is_flag=True)
@click.option("--provider", "-p", default=None, help="Override LLM provider")
def pr_cmd(pr_ref: str, repo: Optional[str], config: str, output: Optional[str], verbose: bool, provider: Optional[str]):
    """Analyze dependency changes in a GitHub Pull Request.

    \b
    PR_REF can be:
      - Full PR URL: https://github.com/owner/repo/pull/123
      - PR number:   123  (requires --repo owner/name)
    """
    console.print(Panel(Text(LOGO, style="bold cyan"), border_style="cyan", padding=0))

    cfg = _load_config(config)
    if provider:
        cfg.setdefault("llm", {})["provider"] = provider

    github_token = os.environ.get("GITHUB_TOKEN", "")
    if not github_token:
        console.print("[yellow]⚠ GITHUB_TOKEN not set — rate limits will apply.[/yellow]\n")

    from core.parser import parse_pr_url, parse_github_pr
    from core.pipeline import run_pipeline
    from llm import create_provider

    if pr_ref.startswith("http"):
        console.print(f"[bold green]▶ Analyzing PR:[/bold green] {pr_ref}\n")
        upgrades = parse_pr_url(pr_ref, github_token)
        slug = pr_ref.rstrip("/").split("/")[-1]
    else:
        if not repo:
            console.print("[red]--repo is required when PR_REF is a number.[/red]")
            sys.exit(1)
        pr_number = int(pr_ref)
        console.print(f"[bold green]▶ Analyzing PR:[/bold green] {repo}#{pr_number}\n")
        upgrades = parse_github_pr(repo, pr_number, github_token)
        slug = f"PR{pr_number}"

    if not upgrades:
        console.print("[yellow]No dependency changes detected in this PR.[/yellow]")
        sys.exit(0)

    console.print(f"[bold]Found {len(upgrades)} dependency change(s).[/bold]\n")

    llm_provider = create_provider(cfg.get("llm", {}))
    output_path = _get_output_path(output, slug)

    analyses, report = run_pipeline(
        upgrades, llm_provider, output_path=output_path, verbose=verbose
    )

    console.print(f"\n[bold green]✅ Report saved to:[/bold green] {output_path}")
    _print_summary(analyses)


@cli.command("webhook")
@click.option("--config", "-c", default="config.yaml", show_default=True)
@click.option("--host", default="0.0.0.0", show_default=True)
@click.option("--port", default=5000, show_default=True, type=int)
@click.option("--debug", is_flag=True)
def webhook_cmd(config: str, host: str, port: int, debug: bool):
    """Start the GitHub Actions webhook server."""
    console.print(Panel(Text(LOGO, style="bold cyan"), border_style="cyan", padding=0))
    console.print(f"[bold green]▶ Starting webhook server on {host}:{port}[/bold green]")
    console.print(f"   Endpoint: [bold]POST http://{host}:{port}/webhook[/bold]")
    console.print("   Set GITHUB_TOKEN and WEBHOOK_SECRET env vars.\n")

    from github.webhook_handler import run_webhook_server
    run_webhook_server(host=host, port=port, debug=debug)


def _print_summary(analyses):
    from core.semver_classifier import UpgradeType
    from rich.table import Table

    table = Table(title="\n📊 Analysis Summary", show_header=True, header_style="bold magenta")
    table.add_column("Package", style="cyan", no_wrap=True)
    table.add_column("Change", style="white")
    table.add_column("Type", style="yellow")
    table.add_column("Breaking", style="red")
    table.add_column("CVEs", style="blue")
    table.add_column("Recommendation", style="green")

    for a in analyses:
        ut = a.classification.upgrade_type.value
        br = "⚠️ YES" if (a.llm_response and a.llm_response.breaking_changes) else "✅ No"
        cve_count = str(len(a.cve_report.findings))
        rec = a.llm_response.recommendation if a.llm_response else "REVIEW"
        rec_styled = {
            "UPGRADE": "[green]✅ UPGRADE[/green]",
            "HOLD": "[red]🛑 HOLD[/red]",
            "REVIEW": "[yellow]⚠️ REVIEW[/yellow]",
        }.get(rec, rec)
        table.add_row(
            a.package,
            f"{a.old_version} → {a.new_version}",
            ut,
            br,
            cve_count,
            rec_styled,
        )

    console.print(table)


if __name__ == "__main__":
    cli()