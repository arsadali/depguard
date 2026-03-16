"""Orchestrates the full DepGuard analysis pipeline."""

from __future__ import annotations
import sys
import time
from pathlib import Path
from typing import List, Optional

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn

from core.parser import DependencyUpgrade
from core.semver_classifier import classify_upgrade
from core.release_fetcher import fetch_release_notes
from core.cve_checker import check_cves
from core.report_generator import PackageAnalysis, generate_report
from llm.base import BaseLLMProvider

console = Console()


def analyze_single(
        dep: DependencyUpgrade,
        llm_provider: BaseLLMProvider,
        verbose: bool = False,
) -> PackageAnalysis:
    """Run the full 4-step pipeline for one dependency upgrade."""

    group_id    = getattr(dep, "group_id", "")
    artifact_id = getattr(dep, "artifact_id", "")

    # Step 1: SemVer classification
    classification = classify_upgrade(dep.old_version, dep.new_version)
    if verbose:
        console.print(
            f"  [cyan]Step 1[/cyan] SemVer: [bold]{classification.upgrade_type.value}[/bold] "
            f"— {classification.description}"
        )

    # Step 2: Fetch release notes
    release_notes = fetch_release_notes(
        dep.package, dep.old_version, dep.new_version, dep.ecosystem,
        group_id=group_id,
        artifact_id=artifact_id,
    )
    if verbose:
        console.print(
            f"  [cyan]Step 2[/cyan] Release notes: source=[bold]{release_notes.source}[/bold]"
        )

    # Step 3: LLM reasoning — pass ecosystem + Maven coords so prompt is language-aware
    llm_response = None
    try:
        llm_response = llm_provider.analyze(
            package=dep.package,
            old_version=dep.old_version,
            new_version=dep.new_version,
            upgrade_type=classification.upgrade_type.value,
            release_notes=release_notes.content,
            ecosystem=dep.ecosystem,
            group_id=group_id,
            artifact_id=artifact_id,
        )
        if verbose:
            console.print(
                f"  [cyan]Step 3[/cyan] LLM: breaking=[bold]{llm_response.breaking_changes}[/bold], "
                f"recommendation=[bold]{llm_response.recommendation}[/bold]"
            )
    except Exception as e:
        console.print(f"  [red]Step 3 LLM error:[/red] {e}")

    # Step 4: CVE check
    cve_report = check_cves(
        dep.package, dep.old_version, dep.new_version, dep.ecosystem
    )
    if verbose:
        console.print(
            f"  [cyan]Step 4[/cyan] CVEs: found=[bold]{len(cve_report.findings)}[/bold]"
        )

    return PackageAnalysis(
        package=dep.package,
        old_version=dep.old_version,
        new_version=dep.new_version,
        classification=classification,
        release_notes=release_notes,
        llm_response=llm_response,
        cve_report=cve_report,
    )


def run_pipeline(
        upgrades: List[DependencyUpgrade],
        llm_provider: BaseLLMProvider,
        output_path: Optional[str] = None,
        verbose: bool = False,
        report_title: str = "iBus DepGuard AI — Java Dependency Security & Compatibility Report",
) -> tuple[List[PackageAnalysis], str]:
    """Run the full pipeline on all upgrades. Returns (analyses, markdown_report)."""
    analyses: List[PackageAnalysis] = []

    with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=console,
    ) as progress:
        task = progress.add_task("Analyzing dependencies...", total=len(upgrades))

        for dep in upgrades:
            progress.update(
                task,
                description=(
                    f"Analyzing [bold cyan]{dep.package}[/bold cyan] "
                    f"{dep.old_version} → {dep.new_version}"
                ),
            )
            if verbose:
                console.print(
                    f"\n[bold yellow]▶ {dep.package}  "
                    f"{dep.old_version} → {dep.new_version}[/bold yellow]"
                )

            analysis = analyze_single(dep, llm_provider, verbose=verbose)
            analyses.append(analysis)
            progress.advance(task)
            time.sleep(0.5)

    report = generate_report(analyses, output_path=output_path, title=report_title)
    return analyses, report