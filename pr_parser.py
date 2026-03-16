"""GitHub PR parsing utilities."""

from __future__ import annotations
from core.parser import parse_github_pr, parse_pr_url, DependencyUpgrade
from typing import List, Optional


def extract_from_pr_url(url: str, github_token: Optional[str] = None) -> List[DependencyUpgrade]:
    """Extract dependency upgrades from a GitHub PR URL."""
    return parse_pr_url(url, github_token)


def extract_from_pr_number(
    repo: str, pr_number: int, github_token: Optional[str] = None
) -> List[DependencyUpgrade]:
    """Extract dependency upgrades from a GitHub PR by repo + number."""
    return parse_github_pr(repo, pr_number, github_token)
