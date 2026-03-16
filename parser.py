"""Parse dependency upgrade inputs from txt files, raw diff files, and GitHub PR diffs."""

from __future__ import annotations
import re
import os
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional
import requests


@dataclass
class DependencyUpgrade:
    package: str           # groupId:artifactId for Maven, pkg name otherwise
    old_version: str
    new_version: str
    ecosystem: str = "maven"   # maven | gradle
    group_id: str = ""        # Maven only
    artifact_id: str = ""     # Maven only


def parse_txt_file(filepath: str) -> List[DependencyUpgrade]:
    """Parse a plain text file: each line = 'package old_version new_version'."""
    upgrades: List[DependencyUpgrade] = []
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {filepath}")

    with open(path) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 3:
                print(f"[parser] Skipping malformed line {lineno}: {line!r}")
                continue
            upgrades.append(
                DependencyUpgrade(
                    package=parts[0],
                    old_version=parts[1],
                    new_version=parts[2],
                )
            )
    return upgrades


def parse_diff_file(filepath: str) -> List[DependencyUpgrade]:
    """
    Parse a raw unified diff file (e.g. output of `git diff` saved to a file).
    Automatically detects pom.xml, requirements.txt, package.json, etc.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Diff file not found: {filepath}")

    with open(path) as f:
        raw = f.read()

    return _parse_full_diff(raw)


# ── Full diff dispatcher ──────────────────────────────────────────────────────

def _parse_full_diff(diff_text: str) -> List[DependencyUpgrade]:
    """
    Split a multi-file unified diff into per-file chunks and dispatch each
    to the right parser.
    """
    upgrades: List[DependencyUpgrade] = []

    # Split on `diff --git` or `--- a/` headers to get per-file sections
    file_sections = re.split(r"(?=^diff --git )", diff_text, flags=re.MULTILINE)

    for section in file_sections:
        # Extract filename from `diff --git a/foo b/foo` or `--- a/foo`
        fname_match = re.search(
            r"^diff --git a/(.+?) b/", section, re.MULTILINE
        ) or re.search(r"^\-\-\- a/(.+)", section, re.MULTILINE)

        if not fname_match:
            # Try `+++ b/filename` as last resort
            fname_match = re.search(r"^\+\+\+ b/(.+)", section, re.MULTILINE)

        if not fname_match:
            continue

        filename = fname_match.group(1).strip()
        found = _extract_from_diff_chunk(filename, section)
        upgrades.extend(found)

    return upgrades


# ── GitHub PR diff parsing ────────────────────────────────────────────────────

_REQUIREMENTS_RE = re.compile(
    r"^[+-]\s*([A-Za-z0-9_\-\.]+)\s*[=!<>~^]+\s*([\w\.\-\+]+)", re.MULTILINE
)

_PACKAGE_JSON_DEP_RE = re.compile(
    r'"([A-Za-z0-9_\-@/\.]+)"\s*:\s*"([~^]?[\d\.\*x]+)"'
)

_GRADLE_DEP_RE = re.compile(
    r"""[+-].*?['"]([A-Za-z0-9_\.\-]+):([A-Za-z0-9_\.\-]+):([0-9][^\s'"]+)['"]"""
)


def _detect_ecosystem(filename: str) -> str:
    fname = filename.lower()
    if "package.json" in fname:
        return "gradle"
    if "pom.xml" in fname:
        return "maven"
    if "build.gradle" in fname:
        return "gradle"
    return "maven"


def _extract_from_diff_chunk(filename: str, diff_text: str) -> List[DependencyUpgrade]:
    """Dispatch to the right extractor based on filename."""
    fname = filename.lower()

    if "pom.xml" in fname:
        return _extract_pom_xml(diff_text)

    if "build.gradle" in fname:
        return _extract_gradle(diff_text)

    if "package.json" in fname:
        return _extract_package_json(diff_text)

    if (
            "requirements" in fname
            or fname.endswith(".txt")
            or fname.endswith(".cfg")
            or "setup.cfg" in fname
    ):
        return _extract_requirements(diff_text)

    if "pyproject.toml" in fname:
        return _extract_pyproject(diff_text)

    return []


# ── pom.xml parser ────────────────────────────────────────────────────────────

def _strip_xml_tag(line: str, tag: str) -> Optional[str]:
    """Extract inner text of <tag>value</tag> from a diff line (ignoring +/-/ prefix)."""
    m = re.search(rf"<{tag}>\s*([^<]+?)\s*</{tag}>", line)
    return m.group(1).strip() if m else None


def _extract_pom_xml(diff_text: str) -> List[DependencyUpgrade]:
    """
    Stateful pom.xml diff parser.

    Strategy: walk every line in the diff, maintain a rolling context window
    of the surrounding XML to reconstruct the groupId + artifactId for any
    changed <version> line.

    The diff looks like:
        @@ ... @@
         <dependency>
             <groupId>org.springframework.boot</groupId>
             <artifactId>spring-boot-starter-web</artifactId>
        -    <version>2.6.3</version>
        +    <version>3.1.1</version>
         </dependency>

    Context lines (no +/-) tell us the groupId/artifactId.
    Removed/added <version> lines give us old/new versions.
    """
    lines = diff_text.splitlines()
    upgrades: List[DependencyUpgrade] = []

    # Rolling context: last seen groupId / artifactId from context lines
    current_group: str = ""
    current_artifact: str = ""

    # Pending version removal waiting to be matched with an addition
    # key = (groupId, artifactId), value = old_version
    pending_removals: dict[tuple, str] = {}

    for line in lines:
        # Ignore diff headers
        if line.startswith(("diff ", "index ", "--- ", "+++ ", "@@ ")):
            # Reset artifact context at each hunk boundary
            if line.startswith("@@ "):
                current_group = ""
                current_artifact = ""
            continue

        raw = line[1:] if line and line[0] in ("+", "-", " ") else line
        prefix = line[0] if line else " "

        # Track groupId/artifactId from context lines AND from +/- lines
        # (the groupId/artifactId lines themselves are never changed, only <version>)
        grp = _strip_xml_tag(raw, "groupId")
        if grp:
            current_group = grp

        art = _strip_xml_tag(raw, "artifactId")
        if art:
            current_artifact = art

        # Detect <version> change
        ver = _strip_xml_tag(raw, "version")
        if ver and current_group and current_artifact:
            key = (current_group, current_artifact)
            if prefix == "-":
                pending_removals[key] = ver
            elif prefix == "+":
                old_ver = pending_removals.pop(key, None)
                if old_ver and old_ver != ver:
                    package = f"{current_group}:{current_artifact}"
                    upgrades.append(DependencyUpgrade(
                        package=package,
                        old_version=old_ver,
                        new_version=ver,
                        ecosystem="maven",
                        group_id=current_group,
                        artifact_id=current_artifact,
                    ))

        # Reset on closing </dependency> or </plugin> tag
        if re.search(r"</(?:dependency|plugin|parent)>", raw):
            current_group = ""
            current_artifact = ""

    return upgrades


# ── Gradle parser ─────────────────────────────────────────────────────────────

def _extract_gradle(diff_text: str) -> List[DependencyUpgrade]:
    """Extract version bumps from build.gradle unified diff."""
    removed: dict[str, str] = {}
    added: dict[str, str] = {}

    for line in diff_text.splitlines():
        if not line or line[0] not in ("+", "-"):
            continue
        m = _GRADLE_DEP_RE.search(line)
        if not m:
            continue
        group_id, artifact_id, version = m.group(1), m.group(2), m.group(3)
        key = f"{group_id}:{artifact_id}"
        if line[0] == "-":
            removed[key] = version
        else:
            added[key] = version

    upgrades: List[DependencyUpgrade] = []
    for pkg in set(removed) & set(added):
        if removed[pkg] != added[pkg]:
            g, a = pkg.split(":", 1)
            upgrades.append(DependencyUpgrade(
                package=pkg,
                old_version=removed[pkg],
                new_version=added[pkg],
                ecosystem="gradle",
                group_id=g,
                artifact_id=a,
            ))
    return upgrades


# ── requirements.txt parser ───────────────────────────────────────────────────

def _extract_requirements(diff_text: str) -> List[DependencyUpgrade]:
    removed: dict[str, str] = {}
    added: dict[str, str] = {}

    for line in diff_text.splitlines():
        if not line or line[0] not in ("+", "-"):
            continue
        # Skip diff headers
        if line.startswith(("---", "+++")):
            continue
        m = re.match(r"^[+-]\s*([A-Za-z0-9_\-\.]+)\s*[=!<>~^]+\s*([\w\.\-\+]+)", line)
        if not m:
            continue
        pkg, ver = m.group(1).lower(), m.group(2)
        if line[0] == "-":
            removed[pkg] = ver
        else:
            added[pkg] = ver

    upgrades: List[DependencyUpgrade] = []
    for pkg in set(removed) & set(added):
        if removed[pkg] != added[pkg]:
            upgrades.append(DependencyUpgrade(
                package=pkg, old_version=removed[pkg], new_version=added[pkg], ecosystem="maven"
            ))
    return upgrades


# ── pyproject.toml parser ─────────────────────────────────────────────────────

def _extract_pyproject(diff_text: str) -> List[DependencyUpgrade]:
    removed: dict[str, str] = {}
    added: dict[str, str] = {}

    for line in diff_text.splitlines():
        if not line or line[0] not in ("+", "-"):
            continue
        m = re.match(r'^[+-]\s*"?([A-Za-z0-9_\-\.]+)\s*[>=!<~^]+\s*([\d\.]+)', line)
        if not m:
            continue
        pkg, ver = m.group(1).lower(), m.group(2)
        if line[0] == "-":
            removed[pkg] = ver
        else:
            added[pkg] = ver

    upgrades: List[DependencyUpgrade] = []
    for pkg in set(removed) & set(added):
        if removed[pkg] != added[pkg]:
            upgrades.append(DependencyUpgrade(
                package=pkg, old_version=removed[pkg], new_version=added[pkg], ecosystem="maven"
            ))
    return upgrades


# ── package.json parser ───────────────────────────────────────────────────────

def _extract_package_json(diff_text: str) -> List[DependencyUpgrade]:
    removed: dict[str, str] = {}
    added: dict[str, str] = {}

    for line in diff_text.splitlines():
        if not line or line[0] not in ("+", "-"):
            continue
        stripped = line[1:].strip()
        m = _PACKAGE_JSON_DEP_RE.search(stripped)
        if not m:
            continue
        pkg, ver = m.group(1), m.group(2).lstrip("^~")
        if line[0] == "-":
            removed[pkg] = ver
        else:
            added[pkg] = ver

    upgrades: List[DependencyUpgrade] = []
    for pkg in set(removed) & set(added):
        if removed[pkg] != added[pkg]:
            upgrades.append(DependencyUpgrade(
                package=pkg, old_version=removed[pkg], new_version=added[pkg], ecosystem="gradle"
            ))
    return upgrades


# ── GitHub PR API ─────────────────────────────────────────────────────────────

def parse_github_pr(
        repo: str,
        pr_number: int,
        github_token: Optional[str] = None,
) -> List[DependencyUpgrade]:
    """Fetch PR diff from GitHub API and extract dependency changes."""
    token = github_token or os.environ.get("GITHUB_TOKEN", "")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    url = f"https://api.github.com/repos/{repo}/pulls/{pr_number}/files"
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    files = resp.json()

    dep_files = [
        f for f in files
        if any(
            name in f["filename"].lower()
            for name in [
                "requirements", "pyproject.toml", "setup.cfg",
                "package.json", "pom.xml", "build.gradle",
            ]
        )
    ]

    upgrades: List[DependencyUpgrade] = []
    for file_info in dep_files:
        patch = file_info.get("patch", "")
        if patch:
            found = _extract_from_diff_chunk(file_info["filename"], patch)
            upgrades.extend(found)

    return upgrades


def parse_pr_url(url: str, github_token: Optional[str] = None) -> List[DependencyUpgrade]:
    """Parse a GitHub PR URL like https://github.com/owner/repo/pull/123."""
    m = re.match(
        r"https?://github\.com/([^/]+/[^/]+)/pull/(\d+)", url.rstrip("/")
    )
    if not m:
        raise ValueError(f"Invalid GitHub PR URL: {url}")
    repo, pr_number = m.group(1), int(m.group(2))
    return parse_github_pr(repo, pr_number, github_token)