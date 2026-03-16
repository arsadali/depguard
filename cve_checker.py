"""CVE / vulnerability checking via OSV.dev, NVD, and GitHub Advisory Database."""

from __future__ import annotations
import os
import sys
import time
import json
import logging
import re
from dataclasses import dataclass, field
from typing import List, Optional, Tuple
import requests

# ── Logging ───────────────────────────────────────────────────────────────────
_DEBUG = os.environ.get("DEPGUARD_DEBUG", "0") == "1"

def _log(msg: str):
    print(f"[CVE] {msg}", file=sys.stderr, flush=True)

def _debug(msg: str):
    if _DEBUG:
        print(f"[CVE:DEBUG] {msg}", file=sys.stderr, flush=True)


# ── Data classes ──────────────────────────────────────────────────────────────

@dataclass
class CVEFinding:
    # ── Identity ──────────────────────────────────────────────────────────────
    cve_id:       str
    ghsa_id:      Optional[str]   = None   # GHSA-xxxx-xxxx-xxxx

    # ── Severity ──────────────────────────────────────────────────────────────
    severity:     str             = "UNKNOWN"   # CRITICAL | HIGH | MEDIUM | LOW | UNKNOWN
    cvss_score:   Optional[float] = None        # base score e.g. 7.5
    cvss_vector:  Optional[str]   = None        # CVSS:3.1/AV:N/AC:L/...

    # ── CVSS breakdown (from NVD) ─────────────────────────────────────────────
    attack_vector:       Optional[str] = None   # NETWORK | ADJACENT | LOCAL | PHYSICAL
    attack_complexity:   Optional[str] = None   # LOW | HIGH
    privileges_required: Optional[str] = None   # NONE | LOW | HIGH
    user_interaction:    Optional[str] = None   # NONE | REQUIRED
    confidentiality:     Optional[str] = None   # NONE | LOW | HIGH
    integrity:           Optional[str] = None   # NONE | LOW | HIGH
    availability:        Optional[str] = None   # NONE | LOW | HIGH
    exploitability:      Optional[float] = None
    impact_score:        Optional[float] = None
    cwe:                 Optional[str]  = None  # CWE-400, CWE-79, etc.

    # ── Description & timeline ────────────────────────────────────────────────
    description:         str            = ""
    published:           Optional[str]  = None  # ISO date string
    last_modified:       Optional[str]  = None
    vuln_status:         Optional[str]  = None  # Analyzed | Modified | Awaiting Analysis

    # ── Version context ───────────────────────────────────────────────────────
    vulnerable_range:    Optional[str]  = None  # e.g. ">= 2.0.0, < 2.14.0"
    patched_version:     Optional[str]  = None  # first version that fixes it
    status:              str            = "unknown"  # fixed_in_new | exists_in_new | unknown

    # ── Provenance ────────────────────────────────────────────────────────────
    sources:             List[str]      = field(default_factory=list)  # [osv, nvd, github_advisory]
    references:          List[str]      = field(default_factory=list)  # URLs


# Source status constants used in CVEReport.source_status
_SRC_OK       = "ok"        # returned >= 1 CVE
_SRC_EMPTY    = "empty"     # connected but returned 0 results
_SRC_ERROR    = "error"     # connection / HTTP failure
_SRC_SKIPPED  = "skipped"   # not attempted (e.g. no token, wrong ecosystem)


@dataclass
class CVEReport:
    package:        str
    old_version:    str
    new_version:    str
    findings:       List[CVEFinding] = field(default_factory=list)
    errors:         List[str]        = field(default_factory=list)
    # Per-source query outcome — populated by check_cves waterfall
    source_status:  dict             = field(default_factory=dict)
    # True when every source was attempted but returned 0 findings
    all_sources_empty: bool          = False

    @property
    def has_critical_or_high(self) -> bool:
        return any(f.severity in ("CRITICAL", "HIGH") for f in self.findings)

    @property
    def fixed_cves(self) -> List[CVEFinding]:
        return [f for f in self.findings if f.status == "fixed_in_new"]

    @property
    def new_cves(self) -> List[CVEFinding]:
        return [f for f in self.findings if f.status == "exists_in_new"]



# ── Environment validation ─────────────────────────────────────────────────────

def validate_env() -> dict:
    """
    Read and validate all CVE-related env vars. Returns a status dict.
    Call this at CLI startup to surface misconfigured tokens early.
    """
    results = {}

    def _check(var: str, label: str, required: bool = False) -> dict:
        raw     = os.environ.get(var)           # None if completely absent
        if raw is None:
            return {"set": False, "valid": False, "raw_len": 0,
                    "note": f"Not set — export {var}=<value> or add to .env"}
        stripped = raw.strip()
        if not stripped:
            return {"set": True, "valid": False, "raw_len": len(raw),
                    "note": f"⚠️  Set but EMPTY after strip() — "
                            f"check for trailing spaces or newlines in .env "
                            f"(raw length={len(raw)})"}
        preview = stripped[:6] + "..." if len(stripped) > 6 else stripped
        return {"set": True, "valid": True, "raw_len": len(raw),
                "note": f"✓ ({preview})  length={len(stripped)}"}

    results["GITHUB_TOKEN"]   = _check("GITHUB_TOKEN",   "GitHub Advisory DB")
    results["NVD_API_KEY"]    = _check("NVD_API_KEY",    "NVD / NIST")
    results["OSSINDEX_USER"]  = _check("OSSINDEX_USER",  "Sonatype OSS Index user")
    results["OSSINDEX_TOKEN"] = _check("OSSINDEX_TOKEN", "Sonatype OSS Index token")
    return results


def print_env_status():
    """Print a formatted table of all CVE env vars and their status."""
    status = validate_env()
    print("[CVE] ── Environment variable status ──────────────────────────", file=sys.stderr)
    for var, info in status.items():
        print(f"[CVE]   {var:<20}: {info['note']}", file=sys.stderr)
    print("[CVE] ──────────────────────────────────────────────────────────", file=sys.stderr)

# ── Ecosystem maps ────────────────────────────────────────────────────────────

_OSV_ECO: dict[str, str] = {
    "maven":  "Maven",
    "gradle": "Maven",
}

_GH_ECO: dict[str, str] = {
    "maven":  "MAVEN",
    "gradle": "MAVEN",
}


def _osv_package_name(package: str, ecosystem: str) -> str:
    if ecosystem in ("maven", "gradle") and ":" in package:
        return package.split(":", 1)[1]
    return package

def _gh_package_name(package: str, ecosystem: str) -> str:
    if ecosystem in ("maven", "gradle") and ":" in package:
        return package.split(":", 1)[1]
    return package


# ── HTTP helpers ──────────────────────────────────────────────────────────────

def _post(url: str, payload: dict, timeout: int = 20) -> Tuple[Optional[dict], Optional[str]]:
    _debug(f"POST {url}  payload={json.dumps(payload)[:200]}")
    try:
        r = requests.post(url, json=payload, timeout=timeout)
        _debug(f"  → HTTP {r.status_code}  body={r.text[:300]}")
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}: {r.text[:200]}"
        return r.json(), None
    except requests.exceptions.ConnectionError as e:
        return None, f"Connection error: {e}"
    except requests.exceptions.Timeout:
        return None, f"Timeout after {timeout}s"
    except Exception as e:
        return None, str(e)


def _get(url: str, params: dict = None, headers: dict = None, timeout: int = 20) -> Tuple[Optional[dict], Optional[str]]:
    _debug(f"GET {url}  params={params}")
    try:
        r = requests.get(url, params=params, headers=headers or {}, timeout=timeout)
        _debug(f"  → HTTP {r.status_code}  body={r.text[:300]}")
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}: {r.text[:200]}"
        return r.json(), None
    except requests.exceptions.ConnectionError as e:
        return None, f"Connection error: {e}"
    except requests.exceptions.Timeout:
        return None, f"Timeout after {timeout}s"
    except Exception as e:
        return None, str(e)


# ── Version helpers ────────────────────────────────────────────────────────────

def _parse_ver(v: str):
    from packaging.version import Version, InvalidVersion
    try:
        return Version(str(v).strip())
    except (InvalidVersion, TypeError):
        return None



# ── Spring Boot → transitive version mapping ─────────────────────────────────
# Spring Boot CVEs are often filed against transitive deps (spring-webmvc,
# spring-framework, log4j-core, etc.) with THEIR version numbers, not the
# Spring Boot version. We map Boot versions to their bundled dep versions so
# _version_in_range() can match correctly.
#
# Format: {boot_version: {dep_artifact: dep_version}}
# Source: https://docs.spring.io/spring-boot/docs/current/reference/html/dependency-versions.html

_SPRING_BOOT_DEP_VERSIONS: dict[str, dict[str, str]] = {
    "2.5.0":  {"spring-webmvc": "5.3.7",  "spring-framework": "5.3.7",  "log4j-core": "2.14.1"},
    "2.5.14": {"spring-webmvc": "5.3.20", "spring-framework": "5.3.20", "log4j-core": "2.17.2"},
    "2.6.0":  {"spring-webmvc": "5.3.13", "spring-framework": "5.3.13", "log4j-core": "2.17.0"},
    "2.6.3":  {"spring-webmvc": "5.3.15", "spring-framework": "5.3.15", "log4j-core": "2.17.1"},
    "2.6.6":  {"spring-webmvc": "5.3.18", "spring-framework": "5.3.18", "log4j-core": "2.17.2"},
    "2.6.14": {"spring-webmvc": "5.3.27", "spring-framework": "5.3.27", "log4j-core": "2.19.0"},
    "2.7.0":  {"spring-webmvc": "5.3.20", "spring-framework": "5.3.20", "log4j-core": "2.17.2"},
    "2.7.5":  {"spring-webmvc": "5.3.23", "spring-framework": "5.3.23", "log4j-core": "2.19.0"},
    "2.7.14": {"spring-webmvc": "5.3.29", "spring-framework": "5.3.29", "log4j-core": "2.20.0"},
    "3.0.0":  {"spring-webmvc": "6.0.2",  "spring-framework": "6.0.2",  "log4j-core": "2.19.0"},
    "3.0.6":  {"spring-webmvc": "6.0.8",  "spring-framework": "6.0.8",  "log4j-core": "2.20.0"},
    "3.1.0":  {"spring-webmvc": "6.0.9",  "spring-framework": "6.0.9",  "log4j-core": "2.20.0"},
    "3.1.1":  {"spring-webmvc": "6.0.11", "spring-framework": "6.0.11", "log4j-core": "2.20.0"},
    "3.1.5":  {"spring-webmvc": "6.0.13", "spring-framework": "6.0.13", "log4j-core": "2.21.0"},
    "3.2.0":  {"spring-webmvc": "6.1.1",  "spring-framework": "6.1.1",  "log4j-core": "2.21.1"},
}

def _resolve_transitive_version(artifact: str, boot_version: str) -> Optional[str]:
    """
    Given a Spring Boot version, return the bundled version of a transitive dep.
    Uses nearest-match (floor) if exact version not in table.
    """
    if not artifact or not boot_version:
        return None

    from packaging.version import Version, InvalidVersion
    try:
        target = Version(boot_version)
    except InvalidVersion:
        return None

    best_boot   = None
    best_ver_obj = None
    for bv in _SPRING_BOOT_DEP_VERSIONS:
        try:
            bv_obj = Version(bv)
        except InvalidVersion:
            continue
        if bv_obj <= target:
            if best_ver_obj is None or bv_obj > best_ver_obj:
                best_ver_obj = bv_obj
                best_boot    = bv

    if best_boot:
        return _SPRING_BOOT_DEP_VERSIONS[best_boot].get(artifact)
    return None


def _version_in_range_for_package(
        check_version: str,
        affected_entry: dict,
        package: str,          # the artifact we queried (e.g. spring-boot-starter-web)
        ecosystem: str,
) -> bool:
    """
    Like _version_in_range but handles transitive dep version mismatches.

    If the affected entry's package name differs from what we queried
    (e.g. CVE is for spring-webmvc but we queried spring-boot-starter-web),
    try to resolve the transitive version before checking the range.
    """
    pkg_name = (affected_entry.get("package") or {}).get("name", "")

    # Direct match — use the version as-is
    if not pkg_name or pkg_name == package:
        return _version_in_range(check_version, [affected_entry])

    # Transitive dep mismatch — resolve via Spring Boot mapping
    is_spring_boot = any(x in package for x in ("spring-boot", "spring-starter"))
    if is_spring_boot:
        transitive_ver = _resolve_transitive_version(pkg_name, check_version)
        if transitive_ver:
            _debug(f"    transitive resolve: {package}@{check_version} -> {pkg_name}@{transitive_ver}")
            return _version_in_range(transitive_ver, [affected_entry])

    # Unknown transitive — fall back to direct check (may be wrong but better than nothing)
    return _version_in_range(check_version, [affected_entry])

def _version_in_range(version: str, affected: list) -> bool:
    v = _parse_ver(version)
    if v is None:
        return False

    for aff in affected:
        explicit = aff.get("versions", [])
        if explicit and version in explicit:
            return True

        for r in aff.get("ranges", []):
            if r.get("type") not in ("ECOSYSTEM", "SEMVER"):
                continue

            introduced   = None
            fixed        = None
            last_affected = None

            for event in r.get("events", []):
                if "introduced" in event:
                    raw = event["introduced"]
                    introduced = _parse_ver("0.0.0") if raw in ("0", "") else _parse_ver(raw)
                if "fixed" in event:
                    fixed = _parse_ver(event["fixed"])
                if "last_affected" in event:
                    last_affected = _parse_ver(event["last_affected"])

            if introduced is None:
                continue

            if last_affected is not None:
                if introduced <= v <= last_affected:
                    return True
                continue

            if v >= introduced:
                if fixed is None or v < fixed:
                    return True

    return False


def _determine_status(
        old_ver: str, new_ver: str, affected: list,
        package: str = "", ecosystem: str = ""
) -> str:
    """
    Check all affected[] entries. For each entry, use package-aware range check
    so transitive dep version spaces (e.g. spring-webmvc inside spring-boot) are
    resolved correctly before comparing.
    """
    in_old = any(
        _version_in_range_for_package(old_ver, aff, package, ecosystem)
        for aff in affected
    ) if affected else _version_in_range(old_ver, affected)

    in_new = any(
        _version_in_range_for_package(new_ver, aff, package, ecosystem)
        for aff in affected
    ) if affected else _version_in_range(new_ver, affected)

    _debug(f"    status: in_old={in_old}  in_new={in_new}  pkg={package}")
    if in_new:
        return "exists_in_new"
    if in_old:
        return "fixed_in_new"
    return "unknown"


def _vuln_range_str(affected: list) -> Optional[str]:
    """Build a human-readable range string from OSV affected[]."""
    parts = []
    for aff in affected:
        for r in aff.get("ranges", []):
            if r.get("type") not in ("ECOSYSTEM", "SEMVER"):
                continue
            events  = r.get("events", [])
            intro   = next((e["introduced"] for e in events if "introduced" in e), None)
            fixed   = next((e["fixed"]      for e in events if "fixed"      in e), None)
            last    = next((e["last_affected"] for e in events if "last_affected" in e), None)
            if intro and fixed:
                parts.append(f">= {intro}, < {fixed}")
            elif intro and last:
                parts.append(f">= {intro}, <= {last}")
            elif intro:
                parts.append(f">= {intro} (no fix yet)")
    return "  |  ".join(parts) if parts else None


# ── Severity ──────────────────────────────────────────────────────────────────

_SEV_RANK = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "UNKNOWN": 0}


def _score_to_severity(score: float) -> str:
    if score >= 9.0: return "CRITICAL"
    if score >= 7.0: return "HIGH"
    if score >= 4.0: return "MEDIUM"
    return "LOW"


def _osv_severity(vuln: dict) -> Tuple[str, Optional[float], Optional[str]]:
    """Return (severity_label, cvss_score, cvss_vector) from an OSV vuln entry."""
    best_label  = "UNKNOWN"
    best_score  = None
    best_vector = None
    for s in vuln.get("severity", []):
        if s.get("type") in ("CVSS_V3", "CVSS_V4"):
            try:
                score  = float(s.get("score", 0))
                label  = _score_to_severity(score)
                vector = s.get("score")   # OSV stores the vector string in "score" field for some entries
            except (TypeError, ValueError):
                continue
            if _SEV_RANK[label] > _SEV_RANK[best_label]:
                best_label  = label
                best_score  = score
                best_vector = s.get("score") if "/" in str(s.get("score","")) else None
    return best_label, best_score, best_vector


# ── OSV source → CVEFinding ────────────────────────────────────────────────────

def _osv_to_finding(vuln: dict, old_ver: str, new_ver: str, package: str = "", ecosystem: str = "") -> CVEFinding:
    aliases  = vuln.get("aliases", [])
    cve_id   = (
            next((a for a in aliases if a.startswith("CVE-")), None)
            or next((a for a in aliases if a.startswith("GHSA-")), None)
            or vuln.get("id", "UNKNOWN")
    )
    ghsa_id  = next((a for a in aliases if a.startswith("GHSA-")), None) or (
        vuln.get("id") if (vuln.get("id","")).startswith("GHSA-") else None
    )
    affected = vuln.get("affected", [])
    sev, score, vector = _osv_severity(vuln)
    refs = [r.get("url","") for r in vuln.get("references", []) if r.get("url")]

    # patched version: first fixed event across all affected entries
    patched = None
    for aff in affected:
        for r in aff.get("ranges", []):
            for e in r.get("events", []):
                if "fixed" in e:
                    patched = e["fixed"]
                    break
            if patched:
                break
        if patched:
            break

    return CVEFinding(
        cve_id           = cve_id,
        ghsa_id          = ghsa_id,
        severity         = sev,
        cvss_score       = score,
        cvss_vector      = vector,
        description      = (vuln.get("summary") or vuln.get("details") or "")[:500],
        published        = vuln.get("published"),
        last_modified    = vuln.get("modified"),
        vulnerable_range = _vuln_range_str(affected),
        patched_version  = patched,
        status           = _determine_status(old_ver, new_ver, affected, package, ecosystem),
        sources          = ["osv"],
        references       = refs[:6],
    )


# ── NVD source → CVEFinding ────────────────────────────────────────────────────

def _nvd_to_finding(item: dict) -> CVEFinding:
    cve     = item.get("cve", {})
    cve_id  = cve.get("id", "UNKNOWN")
    desc    = next(
        (d["value"] for d in cve.get("descriptions", []) if d.get("lang") == "en"), ""
    )[:500]

    metrics    = cve.get("metrics", {})
    cvss_score = None
    severity   = "UNKNOWN"
    vector     = None
    av = ac = pr = ui = conf = integ = avail = None
    exploit_score = impact_score = None

    for key in ("cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        if metrics.get(key):
            m          = metrics[key][0].get("cvssData", {})
            cvss_score = m.get("baseScore")
            severity   = m.get("baseSeverity", "UNKNOWN").upper()
            vector     = m.get("vectorString")
            av         = m.get("attackVector")
            ac         = m.get("attackComplexity")
            pr         = m.get("privilegesRequired")
            ui         = m.get("userInteraction")
            conf       = m.get("confidentialityImpact")
            integ      = m.get("integrityImpact")
            avail      = m.get("availabilityImpact")
            exploit_score = metrics[key][0].get("exploitabilityScore")
            impact_score  = metrics[key][0].get("impactScore")
            break

    # CWE
    cwe = None
    for w in cve.get("weaknesses", []):
        for wd in w.get("description", []):
            if wd.get("lang") == "en" and wd.get("value","").startswith("CWE-"):
                cwe = wd["value"]
                break
        if cwe:
            break

    refs = [r.get("url","") for r in cve.get("references", []) if r.get("url")]

    return CVEFinding(
        cve_id               = cve_id,
        severity             = severity,
        cvss_score           = cvss_score,
        cvss_vector          = vector,
        attack_vector        = av,
        attack_complexity    = ac,
        privileges_required  = pr,
        user_interaction     = ui,
        confidentiality      = conf,
        integrity            = integ,
        availability         = avail,
        exploitability       = exploit_score,
        impact_score         = impact_score,
        cwe                  = cwe,
        description          = desc,
        published            = cve.get("published"),
        last_modified        = cve.get("lastModified"),
        vuln_status          = cve.get("vulnStatus"),
        status               = "unknown",   # NVD has no per-version filter
        sources              = ["nvd"],
        references           = refs[:6],
    )


# ── Merge OSV + NVD into one rich CVEFinding ──────────────────────────────────

def _merge(osv: CVEFinding, nvd: CVEFinding) -> CVEFinding:
    """
    Merge NVD fields into an OSV finding.
    OSV wins on: status, vulnerable_range, patched_version, ghsa_id (version-aware data)
    NVD wins on: CVSS breakdown, CWE, attack vector, published date, vuln_status
    Best of both: description (longer wins), cvss_score (prefer NVD), references (union)
    """
    merged = CVEFinding(
        cve_id     = osv.cve_id,
        ghsa_id    = osv.ghsa_id,

        # Severity: prefer NVD's richer breakdown, fall back to OSV
        severity             = nvd.severity   if nvd.severity   != "UNKNOWN" else osv.severity,
        cvss_score           = nvd.cvss_score if nvd.cvss_score is not None  else osv.cvss_score,
        cvss_vector          = nvd.cvss_vector  or osv.cvss_vector,
        attack_vector        = nvd.attack_vector,
        attack_complexity    = nvd.attack_complexity,
        privileges_required  = nvd.privileges_required,
        user_interaction     = nvd.user_interaction,
        confidentiality      = nvd.confidentiality,
        integrity            = nvd.integrity,
        availability         = nvd.availability,
        exploitability       = nvd.exploitability,
        impact_score         = nvd.impact_score,
        cwe                  = nvd.cwe,

        # Description: longer one wins (NVD tends to be more detailed)
        description   = nvd.description if len(nvd.description) > len(osv.description) else osv.description,

        # Timeline: prefer NVD's timestamps
        published     = nvd.published    or osv.published,
        last_modified = nvd.last_modified or osv.last_modified,
        vuln_status   = nvd.vuln_status,

        # Version context: OSV always wins (it has per-version range data)
        vulnerable_range = osv.vulnerable_range,
        patched_version  = osv.patched_version,
        status           = osv.status,

        # Provenance: union of both
        sources    = sorted(set(osv.sources + nvd.sources)),
        references = list(dict.fromkeys(osv.references + nvd.references))[:8],
    )
    return merged


# ── OSV query ─────────────────────────────────────────────────────────────────

def _query_osv(
        package: str, ecosystem: str, old_ver: str, new_ver: str
) -> Tuple[List[CVEFinding], List[str]]:
    eco      = _OSV_ECO.get(ecosystem, "Maven")
    osv_name = _osv_package_name(package, ecosystem)
    errors: List[str] = []

    _log(f"OSV query: package={osv_name!r}  ecosystem={eco!r}  {old_ver} → {new_ver}")

    all_vulns: dict[str, dict] = {}

    for label, payload in [
        ("new_ver",  {"version": new_ver, "package": {"name": osv_name, "ecosystem": eco}}),
        ("old_ver",  {"version": old_ver, "package": {"name": osv_name, "ecosystem": eco}}),
        ("pkg_scan", {"package": {"name": osv_name, "ecosystem": eco}}),
    ]:
        data, err = _post("https://api.osv.dev/v1/query", payload)
        if err:
            msg = f"OSV {label} query failed: {err}"
            _log(f"  ✗ {msg}")
            errors.append(msg)
            continue
        vulns = data.get("vulns", [])
        _log(f"  ✓ {label}: {len(vulns)} vuln(s)")
        for v in vulns:
            vid = v.get("id", "")
            if vid and vid not in all_vulns:
                all_vulns[vid] = v

    _log(f"  Total unique OSV entries: {len(all_vulns)}")

    # Hydrate any entries missing affected[]
    missing = [vid for vid, v in all_vulns.items() if not v.get("affected")]
    if missing:
        _log(f"  Hydrating {len(missing)} entries missing affected[]")
        batch_data, batch_err = _post(
            "https://api.osv.dev/v1/querybatch",
            {"queries": [{"id": vid} for vid in missing]},
        )
        if not batch_err:
            for result in (batch_data or {}).get("results", []):
                for v in result.get("vulns", []):
                    vid = v.get("id", "")
                    if vid and v.get("affected"):
                        all_vulns[vid] = v

        # Per-entry fallback
        still_missing = [vid for vid in missing if not all_vulns.get(vid, {}).get("affected")]
        for vid in still_missing:
            full, err = _get(f"https://api.osv.dev/v1/vulns/{vid}")
            if not err and full and full.get("affected"):
                all_vulns[vid] = full
                _log(f"    hydrated {vid}")

    findings: List[CVEFinding] = []
    for vid, vuln in all_vulns.items():
        f = _osv_to_finding(vuln, old_ver, new_ver, osv_name, ecosystem)
        _log(f"  → {f.cve_id}  severity={f.severity}  status={f.status}  affected={len(vuln.get('affected',[]))}")
        findings.append(f)

    return findings, errors


# ── GitHub Advisory ───────────────────────────────────────────────────────────

_GH_ADVISORY_QUERY = """
query($pkg: String!, $ecosystem: SecurityAdvisoryEcosystem!) {
  securityVulnerabilities(ecosystem: $ecosystem, package: $pkg, first: 20) {
    nodes {
      advisory {
        ghsaId
        summary
        severity
        identifiers { type value }
        cvss { score vectorString }
        publishedAt
      }
      vulnerableVersionRange
      firstPatchedVersion { identifier }
    }
  }
}
"""

def _query_github_advisory(
        package: str, ecosystem: str, old_ver: str, new_ver: str
) -> Tuple[List[CVEFinding], List[str]]:
    raw_token = os.environ.get("GITHUB_TOKEN")
    token     = (raw_token or "").strip()
    if not token:
        if raw_token is None:
            _log("  GitHub Advisory: skipped — GITHUB_TOKEN not in environment")
            _log("  GitHub Advisory: add GITHUB_TOKEN=ghp_xxx to your .env file")
        else:
            _log(f"  GitHub Advisory: skipped — GITHUB_TOKEN is set but empty after strip() "
                 f"(raw length={len(raw_token)}) — check for whitespace in .env")
        return [], []

    eco     = _GH_ECO.get(ecosystem, "MAVEN")
    gh_name = _gh_package_name(package, ecosystem)
    _log(f"GitHub Advisory query: package={gh_name!r}  ecosystem={eco!r}")

    errors: List[str] = []
    findings: List[CVEFinding] = []

    try:
        r = requests.post(
            "https://api.github.com/graphql",
            json={"query": _GH_ADVISORY_QUERY, "variables": {"pkg": gh_name, "ecosystem": eco}},
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            timeout=20,
        )
        if r.status_code != 200:
            return [], [f"HTTP {r.status_code}: {r.text[:200]}"]

        body = r.json()
        if "errors" in body:
            errors.append(f"GraphQL errors: {body['errors']}")

        nodes = (body.get("data",{}).get("securityVulnerabilities",{}).get("nodes",[]))
        _log(f"  ✓ {len(nodes)} advisory node(s)")

        v_old = _parse_ver(old_ver)
        v_new = _parse_ver(new_ver)

        for node in nodes:
            adv     = node.get("advisory", {})
            patched = (node.get("firstPatchedVersion") or {}).get("identifier", "")
            vuln_range = node.get("vulnerableVersionRange", "")

            cve_id = adv.get("ghsaId", "UNKNOWN")
            ghsa_id = adv.get("ghsaId")
            for ident in adv.get("identifiers", []):
                if ident.get("type") == "CVE":
                    cve_id = ident["value"]
                    break

            severity   = adv.get("severity", "UNKNOWN").upper()
            cvss_data  = adv.get("cvss") or {}
            cvss_score = cvss_data.get("score")
            cvss_vec   = cvss_data.get("vectorString")

            status = "unknown"
            if patched and v_old and v_new:
                v_p = _parse_ver(patched)
                if v_p:
                    if v_old < v_p <= v_new:
                        status = "fixed_in_new"
                    elif v_new < v_p:
                        status = "exists_in_new"
            elif not patched:
                status = "exists_in_new"

            findings.append(CVEFinding(
                cve_id          = cve_id,
                ghsa_id         = ghsa_id,
                severity        = severity,
                cvss_score      = cvss_score,
                cvss_vector     = cvss_vec,
                description     = adv.get("summary", ""),
                published       = adv.get("publishedAt"),
                vulnerable_range= vuln_range,
                patched_version = patched or None,
                status          = status,
                sources         = ["github_advisory"],
            ))

    except Exception as e:
        errors.append(str(e))

    return findings, errors


# ── NVD query ─────────────────────────────────────────────────────────────────

def _query_nvd(
        package: str, ecosystem: str, old_ver: str, new_ver: str
) -> Tuple[List[CVEFinding], List[str]]:
    raw_nvd_key = os.environ.get("NVD_API_KEY")
    nvd_key     = (raw_nvd_key or "").strip()
    nvd_headers = {"apiKey": nvd_key} if nvd_key else {}
    search_term = _osv_package_name(package, ecosystem)

    if nvd_key:
        _log(f"NVD query: keyword={search_term!r}  api_key=✓ ({nvd_key[:8]}...)")
    elif raw_nvd_key is not None:
        _log(f"NVD query: keyword={search_term!r}  api_key set but EMPTY after strip "
             f"(raw_len={len(raw_nvd_key)}) — sleeping 6s")
        time.sleep(6)
    else:
        _log(f"NVD query: keyword={search_term!r}  no api_key — sleeping 6s")
        time.sleep(6)

    data, err = _get(
        "https://services.nvd.nist.gov/rest/json/cves/2.0",
        params={"keywordSearch": search_term, "resultsPerPage": 20},
        headers=nvd_headers,
        timeout=30,
    )
    if err:
        _log(f"  ✗ NVD failed: {err}")
        return [], [f"NVD: {err}"]

    items = data.get("vulnerabilities", [])
    _log(f"  ✓ {len(items)} NVD result(s)")

    findings = [_nvd_to_finding(item) for item in items]
    return findings, []



# ── Sonatype OSS Index query ──────────────────────────────────────────────────
# OSS Index queries EXACT versions via the PackageURL (purl) spec.
# This is the most reliable source for Maven CVEs — it directly answers
# "is THIS specific version vulnerable?" without range parsing.
#
# API endpoint: POST https://ossindex.sonatype.org/api/v3/component-report
# Auth: optional — unauthenticated allows 128 components/hour
#       Set OSSINDEX_USER + OSSINDEX_TOKEN for higher limits (free account)
# Purl format: pkg:maven/<groupId>/<artifactId>@<version>

def _maven_purl(package: str, version: str) -> Optional[str]:
    """Build a PackageURL for a Maven artifact."""
    if ":" not in package:
        return None
    group_id, artifact_id = package.split(":", 1)
    # purl spec: pkg:maven/groupId/artifactId@version
    # groupId dots are kept as-is (not converted to slashes)
    return f"pkg:maven/{group_id}/{artifact_id}@{version}"


def _ossindex_severity(score: float) -> str:
    if score >= 9.0: return "CRITICAL"
    if score >= 7.0: return "HIGH"
    if score >= 4.0: return "MEDIUM"
    if score >  0.0: return "LOW"
    return "UNKNOWN"


def _ossindex_to_finding(vuln: dict, status: str) -> CVEFinding:
    """Convert one OSS Index vulnerability entry to a CVEFinding."""
    cve_id = vuln.get("cve") or vuln.get("id", "UNKNOWN")
    if not cve_id.startswith("CVE-") and not cve_id.startswith("GHSA-"):
        cve_id = vuln.get("id", "UNKNOWN")

    score  = vuln.get("cvssScore") or 0.0
    try:
        score = float(score)
    except (TypeError, ValueError):
        score = 0.0

    severity   = _ossindex_severity(score)
    cvss_vec   = vuln.get("cvssVector") or None
    cwe        = vuln.get("cwe") or None
    desc_raw   = vuln.get("description") or vuln.get("title") or ""
    desc       = desc_raw[:500]

    # Parse attack_vector from CVSS vector string  e.g. CVSS:3.1/AV:N/AC:L/...
    av = None
    if cvss_vec:
        m = re.search(r"AV:([NALP])", cvss_vec)
        if m:
            av = {"N": "NETWORK", "A": "ADJACENT", "L": "LOCAL", "P": "PHYSICAL"}.get(m.group(1))

    refs = [vuln.get("reference", "")]
    refs += vuln.get("externalReferences", [])
    refs = [r for r in refs if r][:6]

    return CVEFinding(
        cve_id       = cve_id,
        severity     = severity,
        cvss_score   = score if score > 0 else None,
        cvss_vector  = cvss_vec,
        attack_vector= av,
        cwe          = cwe,
        description  = desc,
        status       = status,
        sources      = ["ossindex"],
        references   = refs,
    )


def _query_ossindex(
        package: str,
        ecosystem: str,
        old_ver: str,
        new_ver: str,
) -> Tuple[List[CVEFinding], List[str]]:
    """
    Query Sonatype OSS Index for CVEs affecting old_version and new_version.

    Sends a single batched POST with two purls (old + new version).
    Returns findings with status already set:
      - in old but NOT in new  →  fixed_in_new
      - in new                 →  exists_in_new

    Auth env vars (optional, raises rate limit from 128 to unlimited):
      OSSINDEX_USER   your Sonatype account email
      OSSINDEX_TOKEN  your OSS Index API token (from account settings)
    """
    if ecosystem not in ("maven", "gradle"):
        _log(f"  OSS Index: skipping non-Maven ecosystem ({ecosystem})")
        return [], []

    old_purl = _maven_purl(package, old_ver)
    new_purl = _maven_purl(package, new_ver)

    if not old_purl or not new_purl:
        return [], [f"OSS Index: could not build purl for {package!r} (expected groupId:artifactId format)"]

    user  = os.environ.get("OSSINDEX_USER",  "").strip()
    token = os.environ.get("OSSINDEX_TOKEN", "").strip()
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if user and token:
        import base64 as _b64
        creds = _b64.b64encode(f"{user}:{token}".encode()).decode()
        headers["Authorization"] = f"Basic {creds}"
        _log(f"  OSS Index: authenticated as {user}")
    else:
        _log(f"  OSS Index: unauthenticated (128 components/hour limit)")

    _log(f"  OSS Index: querying old={old_purl}  new={new_purl}")

    payload = {"coordinates": [old_purl, new_purl]}

    # Always use requests directly so auth headers are included on every call
    data, err = None, None
    try:
        r = requests.post(
            "https://ossindex.sonatype.org/api/v3/component-report",
            json=payload, headers=headers, timeout=30,
        )
        _debug(f"  OSS Index HTTP {r.status_code}  body={r.text[:300]}")
        if r.status_code == 200:
            data = r.json()
        elif r.status_code == 401:
            err = "OSS Index: HTTP 401 Unauthorized — check OSSINDEX_USER and OSSINDEX_TOKEN"
        elif r.status_code == 429:
            err = "OSS Index: HTTP 429 rate limited — set OSSINDEX_USER + OSSINDEX_TOKEN (free account) for higher limits"
        else:
            err = f"OSS Index: HTTP {r.status_code}: {r.text[:200]}"
    except requests.exceptions.ConnectionError as e:
        err = f"OSS Index: Connection error: {e}"
    except requests.exceptions.Timeout:
        err = "OSS Index: Timeout after 30s"
    except Exception as e:
        err = f"OSS Index: {e}"

    if err:
        _log(f"  ✗ OSS Index failed: {err}")
        return [], [err]

    # Parse response — list of component report objects
    if not isinstance(data, list):
        return [], ["OSS Index: unexpected response format"]

    # Index results by purl coordinate
    old_vulns: List[dict] = []
    new_vulns: List[dict] = []

    for component in data:
        coord = component.get("coordinates", "")
        vulns = component.get("vulnerabilities", [])
        _log(f"  OSS Index: {coord}  →  {len(vulns)} vuln(s)")
        if coord == old_purl:
            old_vulns = vulns
        elif coord == new_purl:
            new_vulns = vulns

    # Build sets of CVE ids in each version
    old_ids = {(v.get("cve") or v.get("id", "")) for v in old_vulns}
    new_ids = {(v.get("cve") or v.get("id", "")) for v in new_vulns}

    _log(f"  OSS Index: old_ver CVEs={len(old_ids)}  new_ver CVEs={len(new_ids)}")

    findings: List[CVEFinding] = []

    # CVEs in old version
    for vuln in old_vulns:
        vid = vuln.get("cve") or vuln.get("id", "")
        if vid in new_ids:
            status = "exists_in_new"   # still present after upgrade
        else:
            status = "fixed_in_new"    # upgrading resolves this
        findings.append(_ossindex_to_finding(vuln, status))
        _log(f"    {vid}  status={status}  score={vuln.get('cvssScore')}")

    # CVEs only in new version (regressions introduced by the upgrade)
    for vuln in new_vulns:
        vid = vuln.get("cve") or vuln.get("id", "")
        if vid not in old_ids:
            findings.append(_ossindex_to_finding(vuln, "exists_in_new"))
            _log(f"    {vid}  status=exists_in_new (new regression)  score={vuln.get('cvssScore')}")

    return findings, []

# ── Collate: merge OSV + NVD into one record per CVE ─────────────────────────

def _collate(
        osv_findings:      List[CVEFinding],
        nvd_findings:      List[CVEFinding],
        gh_findings:       List[CVEFinding],
        ossindex_findings: List[CVEFinding] = None,
) -> List[CVEFinding]:
    """
    Build a single rich CVEFinding per CVE ID by merging all four sources.

    Source priority:
      status / range / patched  → OSS Index (exact version match) > OSV > GH
      CVSS breakdown / CWE      → NVD (most complete CVSS decomposition)
      cvss_score / severity     → OSS Index or NVD (whichever is set)
      description               → longest of all sources
      sources field             → union of all
    """
    ossindex_findings = ossindex_findings or []

    # ── Step 1: index each source by cve_id ──────────────────────────────────
    by_id: dict[str, dict] = {}   # cve_id -> {"osv": f, "nvd": f, "gh": f, "oss": f}

    for f in osv_findings:
        by_id.setdefault(f.cve_id, {})["osv"] = f

    for f in gh_findings:
        by_id.setdefault(f.cve_id, {})["gh"] = f

    for f in ossindex_findings:
        # OSS Index is exact-version — always keep, even if OSV/GH missed it
        by_id.setdefault(f.cve_id, {})["oss"] = f

    for f in nvd_findings:
        by_id.setdefault(f.cve_id, {})["nvd"] = f

    _log(f"  Collating {len(by_id)} unique CVE IDs from "
         f"OSV={len(osv_findings)} NVD={len(nvd_findings)} "
         f"GH={len(gh_findings)} OSSIndex={len(ossindex_findings)}")

    # ── Step 2: merge each CVE's sources into one rich finding ────────────────
    result: List[CVEFinding] = []
    for cve_id, srcs in by_id.items():
        osv = srcs.get("osv")
        nvd = srcs.get("nvd")
        gh  = srcs.get("gh")
        oss = srcs.get("oss")   # Sonatype OSS Index (exact-version, highest status priority)

        # Choose the best version-aware base:
        # OSS Index > OSV > GH > NVD  (OSS Index is exact-version — most reliable status)
        base = oss or osv or gh or nvd
        if base is None:
            continue

        # Merge NVD detail in for rich CVSS breakdown (attack vector, CWE, etc.)
        if nvd and base is not nvd:
            merged = _merge(base, nvd)
        else:
            merged = base

        # OSS Index gives us exact-version status — apply it on top of everything
        if oss:
            if oss.status != "unknown":
                merged.status = oss.status        # exact-version match wins
            if not merged.cvss_score and oss.cvss_score:
                merged.cvss_score = oss.cvss_score
            if not merged.cwe and oss.cwe:
                merged.cwe = oss.cwe
            if not merged.cvss_vector and oss.cvss_vector:
                merged.cvss_vector = oss.cvss_vector

        # Patch in GH fields if they improve status or patched_version
        if gh:
            if merged.status == "unknown" and gh.status != "unknown":
                merged.status           = gh.status
            if not merged.patched_version and gh.patched_version:
                merged.patched_version  = gh.patched_version
            if not merged.vulnerable_range and gh.vulnerable_range:
                merged.vulnerable_range = gh.vulnerable_range
            if not merged.ghsa_id and gh.ghsa_id:
                merged.ghsa_id = gh.ghsa_id

        # Union all source labels
        all_sources = set(merged.sources)
        if osv: all_sources.add("osv")
        if nvd: all_sources.add("nvd")
        if gh:  all_sources.add("github_advisory")
        if oss: all_sources.add("ossindex")
        merged.sources = sorted(all_sources)

        result.append(merged)

    if not result:
        _log("  ⚠️  collate produced 0 results — all three sources returned empty")

    # Sort: exists_in_new first (most urgent), then fixed_in_new, unknown last
    # Within each group sort by CVSS descending
    _status_rank = {"exists_in_new": 0, "fixed_in_new": 1, "unknown": 2, "exists_in_old_only": 3}
    result.sort(key=lambda x: (_status_rank.get(x.status, 9), -(x.cvss_score or 0)))
    return result


# ── Public API ────────────────────────────────────────────────────────────────

def check_cves(
        package: str,
        old_version: str,
        new_version: str,
        ecosystem: str = "maven",
) -> CVEReport:
    """
    Query CVE databases in waterfall order and return a collated CVEReport.

    Waterfall strategy:
      1. Sonatype OSS Index  — exact purl-based version match (most reliable for Maven)
         If it returns >= 1 finding  →  skip OSV + NVD (they are supplementary)
         If it returns 0 or errors   →  fall through to OSV + NVD
      2. OSV.dev             — version range matching with hydration
      3. NVD / NIST          — CVSS enrichment (always run to enrich, never primary alone)
      4. GitHub Advisory     — supplementary (requires GITHUB_TOKEN)

    If ALL sources return 0 findings:
      - report.all_sources_empty = True
      - report.source_status shows per-source outcome (ok | empty | error | skipped)
      - The report section will render a manual check notice with direct links
        to each CVE repository for the artifact.
    """
    report = CVEReport(package=package, old_version=old_version, new_version=new_version)

    env      = validate_env()
    nvd_key  = os.environ.get("NVD_API_KEY",    "").strip()
    gh_token = os.environ.get("GITHUB_TOKEN",   "").strip()
    oss_user = os.environ.get("OSSINDEX_USER",  "").strip()
    oss_token= os.environ.get("OSSINDEX_TOKEN", "").strip()

    def _env_note(var: str) -> str:
        info = env.get(var, {})
        return info.get("note", "not checked")

    _log(
        f"━━━ CVE check: {package}  {old_version} → {new_version}  [{ecosystem}]\n"
        f"    GITHUB_TOKEN   : {_env_note('GITHUB_TOKEN')}\n"
        f"    NVD_API_KEY    : {_env_note('NVD_API_KEY')}\n"
        f"    OSSINDEX_USER  : {_env_note('OSSINDEX_USER')}\n"
        f"    OSSINDEX_TOKEN : {_env_note('OSSINDEX_TOKEN')}"
    )

    # Surface any tokens that are set but invalid (whitespace / empty after strip)
    for var in ("GITHUB_TOKEN", "NVD_API_KEY", "OSSINDEX_USER", "OSSINDEX_TOKEN"):
        info = env[var]
        if info["set"] and not info["valid"]:
            _log(f"  ⚠️  WARNING: {var} is set but empty after stripping whitespace. "
                 f"Raw length={info['raw_len']}. "
                 f"Check your .env file for trailing spaces or newline characters.")

    # ── TIER 1: Sonatype OSS Index (exact purl — highest confidence) ──────────
    _log("  [1/4] Sonatype OSS Index (exact version match)...")
    oss_findings, oss_errors = _query_ossindex(package, ecosystem, old_version, new_version)
    report.errors.extend(oss_errors)

    if oss_errors and not oss_findings:
        report.source_status["ossindex"] = _SRC_ERROR
        _log(f"  OSS Index: ✗ error — falling through to OSV + NVD")
    elif oss_findings:
        report.source_status["ossindex"] = _SRC_OK
        _log(f"  OSS Index: ✓ {len(oss_findings)} finding(s) — using as primary source")
    else:
        report.source_status["ossindex"] = _SRC_EMPTY
        _log(f"  OSS Index: ○ 0 results — falling through to OSV + NVD")

    # ── TIER 2: OSV.dev — run when OSS Index returns nothing ─────────────────
    osv_findings: List[CVEFinding] = []
    if not oss_findings:
        _log("  [2/4] OSV.dev (version range matching)...")
        osv_findings, osv_errors = _query_osv(package, ecosystem, old_version, new_version)
        report.errors.extend(osv_errors)
        if osv_errors and not osv_findings:
            report.source_status["osv"] = _SRC_ERROR
        elif osv_findings:
            report.source_status["osv"] = _SRC_OK
        else:
            report.source_status["osv"] = _SRC_EMPTY
        _log(f"  OSV: {'✓' if osv_findings else '○'} {len(osv_findings)} finding(s)")
    else:
        report.source_status["osv"] = _SRC_SKIPPED
        _log("  [2/4] OSV.dev: skipped (OSS Index returned results)")

    # ── TIER 3: NVD — always run for CVSS enrichment, but only as primary
    #            when both OSS Index and OSV returned nothing ──────────────────
    _log("  [3/4] NVD / NIST (CVSS enrichment)...")
    nvd_findings, nvd_errors = _query_nvd(package, ecosystem, old_version, new_version)
    report.errors.extend(nvd_errors)
    if nvd_errors and not nvd_findings:
        report.source_status["nvd"] = _SRC_ERROR
    elif nvd_findings:
        report.source_status["nvd"] = _SRC_OK
    else:
        report.source_status["nvd"] = _SRC_EMPTY
    _log(f"  NVD: {'✓' if nvd_findings else '○'} {len(nvd_findings)} finding(s)")

    # ── TIER 4: GitHub Advisory (supplementary) ───────────────────────────────
    _log("  [4/4] GitHub Advisory Database...")
    gh_findings, gh_errors = _query_github_advisory(package, ecosystem, old_version, new_version)
    report.errors.extend(gh_errors)
    if not gh_token:
        report.source_status["github_advisory"] = _SRC_SKIPPED
    elif gh_errors and not gh_findings:
        report.source_status["github_advisory"] = _SRC_ERROR
    elif gh_findings:
        report.source_status["github_advisory"] = _SRC_OK
    else:
        report.source_status["github_advisory"] = _SRC_EMPTY
    _log(f"  GitHub Advisory: {'✓' if gh_findings else ('skipped' if not gh_token else '○')} {len(gh_findings)} finding(s)")

    # ── Collate all sources ────────────────────────────────────────────────────
    report.findings = _collate(osv_findings, nvd_findings, gh_findings, oss_findings)

    # ── Detect all-empty: every attempted source returned nothing ─────────────
    attempted = {src: st for src, st in report.source_status.items() if st != _SRC_SKIPPED}
    all_empty = bool(attempted) and all(st in (_SRC_EMPTY, _SRC_ERROR) for st in attempted.values())
    report.all_sources_empty = all_empty and len(report.findings) == 0

    if report.all_sources_empty:
        _log(
            f"  ⚠️  ALL sources returned 0 CVEs for {package} — "
            f"source status: {report.source_status}"
        )

    _log(
        f"━━━ Result: {len(report.findings)} unique CVE(s)  "
        f"fixed={len(report.fixed_cves)}  present={len(report.new_cves)}  "
        f"all_empty={report.all_sources_empty}  sources={report.source_status}"
    )

    return report