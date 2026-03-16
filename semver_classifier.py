"""SemVer classification for dependency upgrades."""

from __future__ import annotations
import re
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class UpgradeType(str, Enum):
    MAJOR = "MAJOR"
    MINOR = "MINOR"
    PATCH = "PATCH"
    PRE_RELEASE = "PRE_RELEASE"
    UNKNOWN = "UNKNOWN"


@dataclass
class VersionInfo:
    raw: str
    major: Optional[int] = None
    minor: Optional[int] = None
    patch: Optional[int] = None
    pre_release: Optional[str] = None
    is_semver: bool = False


@dataclass
class ClassificationResult:
    upgrade_type: UpgradeType
    old_version: VersionInfo
    new_version: VersionInfo
    description: str
    risk_level: str          # LOW / MEDIUM / HIGH
    likely_breaking: bool


_SEMVER_RE = re.compile(
    r"^v?(\d+)\.(\d+)\.(\d+)"
    r"(?:[-.]?(alpha|beta|rc|pre|dev|a|b)[\.\d]*)?$",
    re.IGNORECASE,
)

# Matches 1-part (2) or 2-part (2.5) versions, with optional pre-release
_SHORT_VER_RE = re.compile(
    r"^v?(\d+)(?:\.(\d+))?"
    r"(?:[-.]?(alpha|beta|rc|pre|dev|a|b)[\.\d]*)?$",
    re.IGNORECASE,
)


def _normalize(raw: str) -> str:
    """
    Pad short versions to 3-part so the main regex can parse them.
      2       -> 2.0.0
      2.5     -> 2.5.0
      2.5.1   -> 2.5.1   (unchanged)
      2.5-rc1 -> 2.5.0-rc1
    """
    raw = raw.strip()
    # Already 3-part — leave alone
    if _SEMVER_RE.match(raw):
        return raw
    m = _SHORT_VER_RE.match(raw)
    if not m:
        return raw  # non-numeric, return as-is
    major     = m.group(1)
    minor     = m.group(2) or "0"
    pre       = m.group(3)
    normalized = f"{major}.{minor}.0"
    if pre:
        normalized += f"-{pre}"
    return normalized


def parse_version(raw: str) -> VersionInfo:
    original = raw.strip()
    normalized = _normalize(original)
    m = _SEMVER_RE.match(normalized)
    if not m:
        return VersionInfo(raw=original, is_semver=False)
    return VersionInfo(
        raw=original,           # keep original for display
        major=int(m.group(1)),
        minor=int(m.group(2)),
        patch=int(m.group(3)),
        pre_release=m.group(4),
        is_semver=True,
    )


def classify_upgrade(old_raw: str, new_raw: str) -> ClassificationResult:
    old = parse_version(old_raw)
    new = parse_version(new_raw)

    if not old.is_semver or not new.is_semver:
        return ClassificationResult(
            upgrade_type=UpgradeType.UNKNOWN,
            old_version=old,
            new_version=new,
            description="Non-SemVer versions — manual review required",
            risk_level="MEDIUM",
            likely_breaking=False,
        )

    if new.pre_release or old.pre_release:
        return ClassificationResult(
            upgrade_type=UpgradeType.PRE_RELEASE,
            old_version=old,
            new_version=new,
            description="Pre-release version involved — treat with caution",
            risk_level="HIGH",
            likely_breaking=True,
        )

    if new.major > old.major:
        return ClassificationResult(
            upgrade_type=UpgradeType.MAJOR,
            old_version=old,
            new_version=new,
            description=f"Major version bump ({old.major} → {new.major}) — likely breaking changes",
            risk_level="HIGH",
            likely_breaking=True,
        )

    if new.minor > old.minor:
        return ClassificationResult(
            upgrade_type=UpgradeType.MINOR,
            old_version=old,
            new_version=new,
            description=f"Minor version bump ({old.minor} → {new.minor}) — new features, possibly passive",
            risk_level="MEDIUM",
            likely_breaking=False,
        )

    if new.patch > old.patch:
        return ClassificationResult(
            upgrade_type=UpgradeType.PATCH,
            old_version=old,
            new_version=new,
            description=f"Patch version bump ({old.patch} → {new.patch}) — bug/security fix, likely safe",
            risk_level="LOW",
            likely_breaking=False,
        )

    # Same version or downgrade
    return ClassificationResult(
        upgrade_type=UpgradeType.UNKNOWN,
        old_version=old,
        new_version=new,
        description="Same version or downgrade detected",
        risk_level="LOW",
        likely_breaking=False,
    )