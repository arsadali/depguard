"""Generate structured Markdown reports from pipeline results."""

from __future__ import annotations
import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from dataclasses import dataclass

from .semver_classifier import ClassificationResult, UpgradeType
from .release_fetcher import ReleaseNotes
from .cve_checker import CVEReport, CVEFinding, _SRC_OK, _SRC_EMPTY, _SRC_ERROR, _SRC_SKIPPED
from llm.base import LLMResponse  # llm is a sibling package at project root


@dataclass
class PackageAnalysis:
    package: str
    old_version: str
    new_version: str
    classification: ClassificationResult
    release_notes: ReleaseNotes
    llm_response: Optional[LLMResponse]
    cve_report: CVEReport


STATUS_EMOJI = {
    "fixed_in_new":      "✅ Fixed in new version",
    "exists_in_new":     "🚨 Present in new version",
    "exists_in_old_only":"⚠️ Only in old version",
    "unknown":           "❓ Status unknown",
}

SEVERITY_EMOJI = {
    "CRITICAL": "🔴 CRITICAL",
    "HIGH":     "🟠 HIGH",
    "MEDIUM":   "🟡 MEDIUM",
    "LOW":      "🟢 LOW",
    "UNKNOWN":  "⚪ UNKNOWN",
}

RECOMMENDATION_EMOJI = {
    "UPGRADE": "✅",
    "HOLD":    "🛑",
    "REVIEW":  "⚠️",
}


def _upgrade_type_badge(ut: UpgradeType) -> str:
    badges = {
        UpgradeType.MAJOR:       "🔴 MAJOR",
        UpgradeType.MINOR:       "🟡 MINOR",
        UpgradeType.PATCH:       "🟢 PATCH",
        UpgradeType.PRE_RELEASE: "🟣 PRE-RELEASE",
        UpgradeType.UNKNOWN:     "⚪ UNKNOWN",
    }
    return badges.get(ut, "⚪ UNKNOWN")


def _cve_row(f: CVEFinding, show_status: bool = False) -> str:
    cvss     = f"{f.cvss_score:.1f}" if f.cvss_score is not None else "N/A"
    desc     = (f.description or "No description available.")[:200].replace("|", "\\|").replace("\n", " ")
    nvd_link = f"[{f.cve_id}](https://nvd.nist.gov/vuln/detail/{f.cve_id})" if f.cve_id.startswith("CVE-") else f"`{f.cve_id}`"
    sev      = SEVERITY_EMOJI.get(f.severity, f.severity)
    sources  = " + ".join(f.sources) if f.sources else "osv"
    cwe      = f.cwe or "—"
    av       = f.attack_vector[:3] if f.attack_vector else "—"   # NET | ADJ | LOC | PHY
    patched  = f.patched_version or "—"
    pub      = (f.published or "")[:10] or "—"
    if show_status:
        status = STATUS_EMOJI.get(f.status, f.status)
        return f"| {nvd_link} | {sev} | {cvss} | {av} | {cwe} | {patched} | {pub} | {sources} | {status} | {desc} |"
    return f"| {nvd_link} | {sev} | {cvss} | {av} | {cwe} | {patched} | {pub} | {sources} | {desc} |"



def _cve_no_data_section(report: CVEReport) -> str:
    """
    Render a manual-check notice when every CVE source returned 0 findings.
    Shows per-source status and direct links to each CVE repository.
    """
    pkg    = report.package
    old_v  = report.old_version
    new_v  = report.new_version
    status = report.source_status   # {source: ok|empty|error|skipped}

    # ── Build per-source status table ────────────────────────────────────────
    _ICON = {_SRC_OK: "✅", _SRC_EMPTY: "○ No data", _SRC_ERROR: "❌ Error", _SRC_SKIPPED: "— Skipped"}
    src_rows = ["| Source | Status | Notes |",
                "|--------|--------|-------|"]

    src_notes = {
        "ossindex":        "Exact purl version match — most reliable for Maven",
        "osv":             "Version range matching across 3 queries",
        "nvd":             "CVSS keyword search",
        "github_advisory": "GraphQL query — requires GITHUB_TOKEN",
    }
    for src in ("ossindex", "osv", "nvd", "github_advisory"):
        st   = status.get(src, _SRC_SKIPPED)
        icon = _ICON.get(st, st)
        note = src_notes.get(src, "")
        if st == _SRC_ERROR and report.errors:
            # Show first relevant error inline
            relevant = next((e for e in report.errors if src in e.lower()), "")
            if relevant:
                note = f"`{relevant[:120]}`"
        src_rows.append(f"| `{src}` | {icon} | {note} |")

    src_table = "\n".join(src_rows)

    # ── Build direct search links for manual lookup ───────────────────────────
    # For Maven: split groupId:artifactId
    group_id    = ""
    artifact_id = pkg
    if ":" in pkg:
        group_id, artifact_id = pkg.split(":", 1)

    # OSS Index purl links for both versions
    def purl(v: str) -> str:
        if group_id:
            return f"pkg:maven/{group_id}/{artifact_id}@{v}"
        return f"pkg:maven/{artifact_id}@{v}"

    old_purl = purl(old_v)
    new_purl = purl(new_v)

    oss_old_url = f"https://ossindex.sonatype.org/component/{old_purl}"
    oss_new_url = f"https://ossindex.sonatype.org/component/{new_purl}"

    # NVD search
    nvd_search  = artifact_id.replace("-", "+")
    nvd_url     = f"https://nvd.nist.gov/vuln/search/results?query={nvd_search}&search_type=all"

    # OSV search
    osv_url     = f"https://osv.dev/list?q={artifact_id}&ecosystem=Maven"

    # GitHub Advisory
    gh_url      = f"https://github.com/advisories?query={artifact_id}"

    # Snyk (bonus — good Maven coverage)
    snyk_url    = f"https://security.snyk.io/vuln/maven/{group_id.replace('.','%2F')}/{artifact_id}" if group_id else ""

    lines = [
        f"> ⚠️ **No CVE data found** for `{pkg}` across all queried sources.",
        f"> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.",
        "",
        "#### 📡 Source Query Status",
        "",
        src_table,
        "",
        "#### 🔍 Manual CVE Lookup — Check These Repositories Directly",
        "",
        f"| Repository | Direct Link ({old_v}) | Direct Link ({new_v}) |",
        f"|------------|----------------------|----------------------|",
        f"| **Sonatype OSS Index** | [View {old_v}]({oss_old_url}) | [View {new_v}]({oss_new_url}) |",
        f"| **NVD / NIST** | [{artifact_id} search]({nvd_url}) | ← same search |",
        f"| **OSV.dev** | [Maven: {artifact_id}]({osv_url}) | ← same search |",
        f"| **GitHub Advisory** | [Search advisories]({gh_url}) | ← same search |",
    ]
    if snyk_url:
        lines.append(f"| **Snyk** | [Snyk Maven: {artifact_id}]({snyk_url}) | ← same page |")

    lines += [
        "",
        "> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.",
        "> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.",
        "",
    ]
    return "\n".join(lines)


def _cve_section(report: CVEReport) -> str:
    """
    Render a rich CVE section split into 3 tables:
      1. CVEs fixed by this upgrade   (fixed_in_new)
      2. CVEs still present in new    (exists_in_new)
      3. CVEs with unknown status     (unknown / old-only)
    """
    if not report.findings:
        return _cve_no_data_section(report)

    fixed   = [f for f in report.findings if f.status == "fixed_in_new"]
    present = [f for f in report.findings if f.status == "exists_in_new"]
    unknown = [f for f in report.findings if f.status in ("unknown", "exists_in_old_only")]

    header_fixed   = "| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Description |"
    divider_fixed  = "|--------|----------|------|---------------|-----|------------|-----------|---------|-------------|"
    header_status  = "| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |"
    divider_status = "|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|"

    lines: List[str] = []

    # Table 1: CVEs in old version FIXED by upgrading
    lines.append(f"#### ✅ Vulnerabilities Fixed by Upgrading ({len(fixed)} CVEs)")
    lines.append("")
    if fixed:
        fixed_sorted = sorted(fixed, key=lambda x: x.cvss_score or 0, reverse=True)
        lines.append(f"> Upgrading from `{report.old_version}` to `{report.new_version}` **resolves** these CVEs.")
        lines.append("")
        lines.append(header_fixed)
        lines.append(divider_fixed)
        for f in fixed_sorted:
            lines.append(_cve_row(f))
    else:
        lines.append(f"_No CVEs from `{report.old_version}` are fixed by this upgrade._")
    lines.append("")

    # Table 2: CVEs still present in NEW version
    lines.append(f"#### 🚨 Vulnerabilities Still Present in New Version ({len(present)} CVEs)")
    lines.append("")
    if present:
        present_sorted = sorted(present, key=lambda x: x.cvss_score or 0, reverse=True)
        lines.append(f"> These CVEs **still affect** `{report.new_version}`. Review before upgrading.")
        lines.append("")
        lines.append(header_fixed)
        lines.append(divider_fixed)
        for f in present_sorted:
            lines.append(_cve_row(f))
    else:
        lines.append(f"_No known CVEs in `{report.new_version}`._")
    lines.append("")

    # Table 3: Unknown / needs manual check
    if unknown:
        lines.append(f"#### ❓ Unknown / Needs Manual Check ({len(unknown)} CVEs)")
        lines.append("")
        lines.append("> Version range data is incomplete for these CVEs. Check NVD directly.")
        lines.append("")
        lines.append(header_status)
        lines.append(divider_status)
        for f in sorted(unknown, key=lambda x: x.cvss_score or 0, reverse=True):
            lines.append(_cve_row(f, show_status=True))
        lines.append("")

    # Summary line
    critical_fixed  = sum(1 for f in fixed   if f.severity == "CRITICAL")
    high_fixed      = sum(1 for f in fixed   if f.severity == "HIGH")
    critical_remain = sum(1 for f in present if f.severity == "CRITICAL")
    high_remain     = sum(1 for f in present if f.severity == "HIGH")

    summary_parts = []
    if fixed:
        summary_parts.append(
            f"**Upgrade fixes:** {len(fixed)} CVE(s)"
            + (f" including {critical_fixed} CRITICAL" if critical_fixed else "")
            + (f", {high_fixed} HIGH" if high_fixed else "")
        )
    if present:
        summary_parts.append(
            f"**Still vulnerable:** {len(present)} CVE(s)"
            + (f" including {critical_remain} CRITICAL" if critical_remain else "")
            + (f", {high_remain} HIGH" if high_remain else "")
        )

    if summary_parts:
        lines.append("> 📊 " + "  |  ".join(summary_parts))
        lines.append("")

    return "\n".join(lines)


def render_package_section(analysis: PackageAnalysis) -> str:
    cls = analysis.classification
    llm = analysis.llm_response
    cve = analysis.cve_report

    # Recommendation logic: blend LLM + CVE data
    if llm:
        recommendation = llm.recommendation
    else:
        recommendation = "REVIEW"

    # Override to UPGRADE if only security fixes found and no new CVEs
    if cve.fixed_cves and not cve.new_cves and recommendation != "HOLD":
        recommendation = "UPGRADE"

    # Override to HOLD if critical/high CVEs in new version
    if any(f.severity in ("CRITICAL", "HIGH") and f.status == "exists_in_new" for f in cve.findings):
        recommendation = "HOLD"

    rec_emoji = RECOMMENDATION_EMOJI.get(recommendation, "⚠️")

    breaking_text = "**Yes** ⚠️" if (llm and llm.breaking_changes) else "No ✅"

    # LLM sections
    if llm:
        reasoning    = llm.reasoning     or "_No reasoning provided._"
        key_changes  = llm.key_changes   or "_No key changes identified._"
        migration    = llm.migration_guide or "_No migration steps required._"
        examples     = llm.code_examples or "_No code examples provided._"
        justification = llm.justification or ""
    else:
        reasoning     = "_LLM analysis unavailable._"
        key_changes   = "_LLM analysis unavailable._"
        migration     = "_LLM analysis unavailable._"
        examples      = "_LLM analysis unavailable._"
        justification = "Manual review recommended."

    # Release notes source
    notes_source = f"_(Source: {analysis.release_notes.source})_"
    if analysis.release_notes.url:
        notes_source = f"_(Source: [{analysis.release_notes.source}]({analysis.release_notes.url}))_"

    notes_preview = analysis.release_notes.content[:1500].strip()
    if len(analysis.release_notes.content) > 1500:
        notes_preview += "\n\n_...truncated. See source for full notes._"

    section = f"""
---

## ☕ `{analysis.package}`: {analysis.old_version} → {analysis.new_version}

### 🏷️ Update Type
{_upgrade_type_badge(cls.upgrade_type)} — {cls.description}

**Risk Level:** {cls.risk_level}

---

### 📋 Release Notes Summary
{notes_source}

<details>
<summary>Click to expand raw release notes</summary>

{notes_preview}

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** {breaking_text}

**Reasoning:**
{reasoning}

**Key Changes:**
{key_changes}

---

### 🔧 Migration Guide

{migration}

{examples}

---

### 🛡️ Security & CVE Analysis

{_cve_section(cve)}

{"**⚠️ CVE query errors:**" + chr(10) + chr(10).join(f"- {e}" for e in cve.errors) + chr(10) if cve.errors else ""}

---

### {rec_emoji} Recommendation: **{recommendation}**

{justification}

"""
    return section


def generate_report(
        analyses: List[PackageAnalysis],
        output_path: Optional[str] = None,
        title: str = "iBus DepGuard — Java Dependency Security & Compatibility Report",
) -> str:
    """Generate a full Markdown report for all analyzed Java/Maven artifacts."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Summary stats
    total    = len(analyses)
    majors   = sum(1 for a in analyses if a.classification.upgrade_type == UpgradeType.MAJOR)
    breaking = sum(1 for a in analyses if a.llm_response and a.llm_response.breaking_changes)
    cves_found = sum(1 for a in analyses if a.cve_report.findings)
    upgrades = sum(1 for a in analyses if (a.llm_response and a.llm_response.recommendation == "UPGRADE"))
    holds    = sum(1 for a in analyses if (a.llm_response and a.llm_response.recommendation == "HOLD"))

    header = f"""# {title}

> **Generated:** {now}
> **Powered by iBus DepGuard**

---

## 📊 Summary

| Metric | Value |
|--------|-------|
| Total artifacts analyzed | {total} |
| Major version bumps | {majors} |
| Breaking changes detected | {breaking} |
| Artifacts with CVEs | {cves_found} |
| Recommended: UPGRADE | {upgrades} |
| Recommended: HOLD | {holds} |

---

## 📋 Artifact Index

"""

    # Index table
    rows = ["| Artifact | Old | New | Type | Breaking | CVEs | Recommendation |",
            "|---------|-----|-----|------|----------|------|----------------|"]
    for a in analyses:
        ut        = _upgrade_type_badge(a.classification.upgrade_type)
        br        = "⚠️ Yes" if (a.llm_response and a.llm_response.breaking_changes) else "✅ No"
        cve_count = len(a.cve_report.findings)
        cve_cell  = f"🛡️ {cve_count}" if cve_count else "✅ 0"
        rec       = a.llm_response.recommendation if a.llm_response else "REVIEW"
        rec_cell  = f"{RECOMMENDATION_EMOJI.get(rec, '')} {rec}"
        rows.append(
            f"| `{a.package}` | {a.old_version} | {a.new_version} | {ut} | {br} | {cve_cell} | {rec_cell} |"
        )

    index = "\n".join(rows)

    body = "\n".join(render_package_section(a) for a in analyses)

    footer = """

---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
"""

    full_report = header + index + "\n" + body + footer

    if output_path:
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(full_report)

    return full_report