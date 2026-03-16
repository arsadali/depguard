"""
Fetch release notes for Java/Maven and Gradle artifacts from GitHub Releases,
Spring project sites, Maven Central, GitHub CHANGELOG, GitHub tags, and synthetic summaries.

Maven priority chain (per artifact):
  1. GitHub Releases  (repo discovered via Maven Central POM SCM tag)
  2. GitHub CHANGELOG.md / CHANGES.md
  3. Spring project release-notes page  (for Spring ecosystem)
  4. Maven Central POM description + SCM metadata
  5. GitHub tags page scraped for release notes
  6. Synthetic summary built from Maven Central version history
"""

from __future__ import annotations
import base64
import os
import re
import time
from dataclasses import dataclass, field
from typing import Optional, List, Tuple
import requests

TIMEOUT = 15  # seconds per HTTP call


@dataclass
class ReleaseNotes:
    source: str          # github_releases | spring_wiki | changelog | maven_central
    # maven_pom | github_tags | unavailable
    content: str
    url: Optional[str] = None
    versions_covered: List[str] = field(default_factory=list)


# ── Shared helpers ────────────────────────────────────────────────────────────

def _get_github_token() -> str:
    return os.environ.get("GITHUB_TOKEN", "")


def _github_headers() -> dict:
    h = {"Accept": "application/vnd.github+json"}
    token = _get_github_token()
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _get(url: str, headers: Optional[dict] = None, timeout: int = TIMEOUT) -> Optional[requests.Response]:
    try:
        r = requests.get(url, headers=headers or {}, timeout=timeout)
        return r if r.status_code == 200 else None
    except Exception:
        return None


def _extract_github_repo(url: str) -> Optional[str]:
    """Extract owner/repo from any GitHub URL."""
    m = re.search(r"github\.com[/:]([^/]+/[^/]+?)(?:\.git|/|$)", url or "")
    return m.group(1).rstrip(".git") if m else None


# ── GitHub Releases ───────────────────────────────────────────────────────────

def _fetch_github_releases(repo: str, old_ver: str, new_ver: str) -> Optional[ReleaseNotes]:
    """Collect release notes for all versions from old_ver+1 up to and including new_ver."""
    r = _get(f"https://api.github.com/repos/{repo}/releases?per_page=50", _github_headers())
    if not r:
        return None

    releases = r.json()
    relevant: List[str] = []
    covered: List[str] = []

    # Normalise a tag to a bare version string for comparison
    def _bare(tag: str) -> str:
        return tag.lstrip("vV").strip()

    for rel in releases:
        tag = _bare(rel.get("tag_name", ""))
        body = (rel.get("body") or "").strip()
        if not body:
            continue
        # Collect the target version and everything between old and new
        if tag == _bare(new_ver) or (
                _bare(old_ver) < tag <= _bare(new_ver)
        ):
            relevant.append(f"### {rel['tag_name']}\n{body}")
            covered.append(tag)

    if relevant:
        return ReleaseNotes(
            source="github_releases",
            content="\n\n".join(relevant)[:8000],
            url=f"https://github.com/{repo}/releases",
            versions_covered=covered,
        )
    return None


def _fetch_github_changelog(repo: str, new_ver: str) -> Optional[ReleaseNotes]:
    """Try common changelog filenames in the GitHub repo."""
    for filename in ["CHANGELOG.md", "CHANGES.md", "HISTORY.md",
                     "RELEASE_NOTES.md", "CHANGELOG.rst", "CHANGELOG.adoc"]:
        r = _get(f"https://api.github.com/repos/{repo}/contents/{filename}", _github_headers())
        if not r:
            continue
        try:
            content = base64.b64decode(r.json()["content"]).decode("utf-8", errors="replace")
            # Try to extract just the section for new_ver
            section = _extract_version_section(content, new_ver)
            return ReleaseNotes(
                source="changelog",
                content=(section or content)[:8000],
                url=f"https://github.com/{repo}/blob/main/{filename}",
                versions_covered=[new_ver] if section else [],
            )
        except Exception:
            continue
    return None


def _extract_version_section(text: str, version: str) -> Optional[str]:
    """Extract the changelog section that matches *version*."""
    # Matches headers like: ## [3.1.1], # 3.1.1, ## v3.1.1 — 2023-07-20
    pattern = re.compile(
        r"(?:^|\n)(#{1,3}[^\n]*\b" + re.escape(version) + r"\b[^\n]*\n.*?)(?=\n#{1,3} |\Z)",
        re.DOTALL,
        )
    m = pattern.search(text)
    return m.group(1).strip() if m else None


def _fetch_github_tags_page(repo: str, new_ver: str) -> Optional[ReleaseNotes]:
    """
    Fall back to scraping the GitHub tags API for annotated tag messages
    when there are no formal Releases.
    """
    r = _get(f"https://api.github.com/repos/{repo}/tags?per_page=50", _github_headers())
    if not r:
        return None

    tags = r.json()
    bare_new = new_ver.lstrip("vV")

    for tag in tags:
        name = tag.get("name", "").lstrip("vV")
        if name != bare_new:
            continue
        # Try to fetch the commit message for the tag
        sha = tag.get("commit", {}).get("sha", "")
        if sha:
            cr = _get(f"https://api.github.com/repos/{repo}/git/commits/{sha}", _github_headers())
            if cr:
                msg = cr.json().get("message", "").strip()
                if len(msg) > 40:
                    return ReleaseNotes(
                        source="github_tags",
                        content=msg[:4000],
                        url=f"https://github.com/{repo}/releases/tag/{tag['name']}",
                        versions_covered=[new_ver],
                    )
    return None


# ── Maven Central ─────────────────────────────────────────────────────────────

# Well-known GitHub repos for popular Maven artifacts (avoids extra API calls)
_KNOWN_MAVEN_REPOS: dict[str, str] = {
    # Spring Boot
    "org.springframework.boot:spring-boot-starter-web":        "spring-projects/spring-boot",
    "org.springframework.boot:spring-boot-starter-data-jpa":   "spring-projects/spring-boot",
    "org.springframework.boot:spring-boot-starter-security":   "spring-projects/spring-boot",
    "org.springframework.boot:spring-boot-starter-test":       "spring-projects/spring-boot",
    "org.springframework.boot:spring-boot-autoconfigure":      "spring-projects/spring-boot",
    "org.springframework.boot:spring-boot":                    "spring-projects/spring-boot",
    # Spring Framework
    "org.springframework:spring-core":                         "spring-projects/spring-framework",
    "org.springframework:spring-context":                      "spring-projects/spring-framework",
    "org.springframework:spring-webmvc":                       "spring-projects/spring-framework",
    "org.springframework:spring-web":                          "spring-projects/spring-framework",
    "org.springframework:spring-jdbc":                         "spring-projects/spring-framework",
    # Spring Security
    "org.springframework.security:spring-security-core":       "spring-projects/spring-security",
    "org.springframework.security:spring-security-web":        "spring-projects/spring-security",
    # Spring Data
    "org.springframework.data:spring-data-commons":            "spring-projects/spring-data-commons",
    "org.springframework.data:spring-data-jpa":                "spring-projects/spring-data-jpa",
    "org.springframework.data:spring-data-mongodb":            "spring-projects/spring-data-mongodb",
    "org.springframework.data:spring-data-redis":              "spring-projects/spring-data-redis",
    # Jackson
    "com.fasterxml.jackson.core:jackson-databind":             "FasterXML/jackson-databind",
    "com.fasterxml.jackson.core:jackson-core":                 "FasterXML/jackson-core",
    "com.fasterxml.jackson.core:jackson-annotations":          "FasterXML/jackson-annotations",
    "com.fasterxml.jackson.datatype:jackson-datatype-jsr310":  "FasterXML/jackson-modules-java8",
    # Apache Commons
    "org.apache.commons:commons-lang3":                        "apache/commons-lang",
    "org.apache.commons:commons-collections4":                 "apache/commons-collections",
    "org.apache.commons:commons-io":                           "apache/commons-io",
    "commons-io:commons-io":                                   "apache/commons-io",
    # Hibernate
    "org.hibernate:hibernate-core":                            "hibernate/hibernate-orm",
    "org.hibernate.orm:hibernate-core":                        "hibernate/hibernate-orm",
    "org.hibernate.validator:hibernate-validator":             "hibernate/hibernate-validator",
    # Logging
    "ch.qos.logback:logback-classic":                          "qos-ch/logback",
    "org.slf4j:slf4j-api":                                     "qos-ch/slf4j",
    "org.apache.logging.log4j:log4j-core":                     "apache/logging-log4j2",
    # Testing
    "org.junit.jupiter:junit-jupiter":                         "junit-team/junit5",
    "org.junit.jupiter:junit-jupiter-api":                     "junit-team/junit5",
    "org.mockito:mockito-core":                                 "mockito/mockito",
    "org.assertj:assertj-core":                                 "assertj/assertj",
    "org.testcontainers:testcontainers":                        "testcontainers/testcontainers-java",
    # Database
    "org.postgresql:postgresql":                               "pgjdbc/pgjdbc",
    "mysql:mysql-connector-java":                              "mysql/mysql-connector-j",
    "com.h2database:h2":                                       "h2database/h2database",
    "org.flywaydb:flyway-core":                                "flyway/flyway",
    "org.liquibase:liquibase-core":                            "liquibase/liquibase",
    # HTTP / REST
    "com.squareup.okhttp3:okhttp":                             "square/okhttp",
    "io.github.openfeign:feign-core":                          "OpenFeign/feign",
    # Utility
    "com.google.guava:guava":                                  "google/guava",
    "org.projectlombok:lombok":                                "projectlombok/lombok",
    "com.google.code.gson:gson":                               "google/gson",
    # Kafka / Messaging
    "org.springframework.kafka:spring-kafka":                  "spring-projects/spring-kafka",
    "org.apache.kafka:kafka-clients":                          "apache/kafka",
    # Cloud
    "io.micrometer:micrometer-core":                           "micrometer-metrics/micrometer",
    "org.springframework.cloud:spring-cloud-starter-gateway":  "spring-cloud/spring-cloud-gateway",
}


def _lookup_known_repo(group_id: str, artifact_id: str) -> Optional[str]:
    """Return the GitHub repo for a known Maven coordinate."""
    key = f"{group_id}:{artifact_id}"
    return _KNOWN_MAVEN_REPOS.get(key)


def _fetch_maven_central_pom(group_id: str, artifact_id: str, version: str) -> Optional[dict]:
    """
    Fetch the POM from Maven Central and extract:
      - description
      - scm.url  (→ GitHub repo)
      - url      (project homepage)
      - name
    """
    group_path = group_id.replace(".", "/")
    pom_url = (
        f"https://repo1.maven.org/maven2"
        f"/{group_path}/{artifact_id}/{version}/{artifact_id}-{version}.pom"
    )
    r = _get(pom_url)
    if not r:
        return None

    xml = r.text
    def _xml_tag(tag: str) -> str:
        m = re.search(rf"<{tag}>\s*(.+?)\s*</{tag}>", xml, re.DOTALL)
        return m.group(1).strip() if m else ""

    return {
        "description": _xml_tag("description"),
        "name":        _xml_tag("name"),
        "url":         _xml_tag("url"),
        "scm_url":     _xml_tag("scm/url") or _xml_tag("url"),
        "pom_url":     pom_url,
    }


def _fetch_maven_central_versions(group_id: str, artifact_id: str) -> List[str]:
    """
    Query Maven Central search API to get all known versions for an artifact.
    Returns versions sorted newest-first.
    """
    group_path = group_id.replace(".", "/")
    # Try maven-metadata.xml first (always available)
    meta_url = (
        f"https://repo1.maven.org/maven2"
        f"/{group_path}/{artifact_id}/maven-metadata.xml"
    )
    r = _get(meta_url)
    if r:
        versions = re.findall(r"<version>([^<]+)</version>", r.text)
        return list(reversed(versions))  # newest first

    # Fallback to search API
    search_url = (
        f"https://search.maven.org/solrsearch/select"
        f"?q=g:{group_id}+AND+a:{artifact_id}&core=gav&rows=20&wt=json"
    )
    r = _get(search_url)
    if r:
        try:
            docs = r.json()["response"]["docs"]
            return [d["v"] for d in docs]
        except Exception:
            pass
    return []


def _build_maven_synthetic_notes(
        group_id: str,
        artifact_id: str,
        old_ver: str,
        new_ver: str,
        pom_meta: Optional[dict],
) -> ReleaseNotes:
    """
    Build a best-effort synthetic release notes entry when no changelog is
    available.  Includes POM description, Maven Central links, and version list.
    """
    versions = _fetch_maven_central_versions(group_id, artifact_id)

    # Versions between old and new (exclusive old, inclusive new)
    try:
        from packaging.version import Version, InvalidVersion
        inter = []
        for v in versions:
            try:
                if Version(old_ver) < Version(v) <= Version(new_ver):
                    inter.append(v)
            except InvalidVersion:
                pass
        inter_str = ", ".join(inter) if inter else new_ver
    except Exception:
        inter_str = new_ver

    coord = f"{group_id}:{artifact_id}"
    mc_url = (
        f"https://search.maven.org/artifact/{group_id}/{artifact_id}/{new_ver}/jar"
    )

    desc = ""
    project_url = ""
    if pom_meta:
        desc = pom_meta.get("description") or pom_meta.get("name") or ""
        project_url = pom_meta.get("url") or ""

    lines = [
        f"**Artifact:** `{coord}`",
        f"**Old version:** {old_ver}",
        f"**New version:** {new_ver}",
        f"**Intermediate versions released:** {inter_str}",
    ]
    if desc:
        lines.append(f"\n**Project description:** {desc}")
    if project_url:
        lines.append(f"**Project URL:** {project_url}")
    lines.append(f"**Maven Central:** {mc_url}")
    lines.append(
        f"\n_Release notes were not found in a GitHub Releases page or CHANGELOG. "
        f"Check the project site or git log for detailed changes._"
    )

    return ReleaseNotes(
        source="maven_central",
        content="\n".join(lines),
        url=mc_url,
        versions_covered=[new_ver],
    )


# ── Spring-specific docs ──────────────────────────────────────────────────────

# Map Spring Boot minor versions to their GitHub milestone / release-notes wiki page
_SPRING_BOOT_RELEASE_NOTES: dict[str, str] = {
    "3.3": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.3-Release-Notes",
    "3.2": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.2-Release-Notes",
    "3.1": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes",
    "3.0": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Release-Notes",
    "2.7": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.7-Release-Notes",
    "2.6": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.6-Release-Notes",
    "2.5": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.5-Release-Notes",
    "2.4": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.4-Release-Notes",
    "2.3": "https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.3-Release-Notes",
}

_SPRING_FRAMEWORK_RELEASE_NOTES: dict[str, str] = {
    "6.1": "https://github.com/spring-projects/spring-framework/wiki/What's-New-in-Spring-Framework-6.x",
    "6.0": "https://github.com/spring-projects/spring-framework/wiki/What's-New-in-Spring-Framework-6.x",
    "5.3": "https://github.com/spring-projects/spring-framework/wiki/What's-New-in-Spring-Framework-5.x",
}

_SPRING_SECURITY_RELEASE_NOTES: dict[str, str] = {
    "6.2": "https://docs.spring.io/spring-security/reference/whats-new.html",
    "6.1": "https://docs.spring.io/spring-security/reference/whats-new.html",
    "6.0": "https://docs.spring.io/spring-security/reference/whats-new.html",
}


def _minor(version: str) -> str:
    """Return the 'MAJOR.MINOR' prefix of a version string."""
    parts = version.split(".")
    return ".".join(parts[:2]) if len(parts) >= 2 else version


def _fetch_spring_wiki(group_id: str, artifact_id: str, new_ver: str) -> Optional[ReleaseNotes]:
    """
    Fetch Spring project release notes from GitHub wiki pages.
    Works for Spring Boot, Spring Framework, Spring Security.
    """
    minor = _minor(new_ver)
    wiki_url: Optional[str] = None

    if group_id == "org.springframework.boot":
        wiki_url = _SPRING_BOOT_RELEASE_NOTES.get(minor)
    elif group_id == "org.springframework":
        wiki_url = _SPRING_FRAMEWORK_RELEASE_NOTES.get(minor)
    elif group_id == "org.springframework.security":
        wiki_url = _SPRING_SECURITY_RELEASE_NOTES.get(minor)

    if not wiki_url:
        return None

    # Fetch the raw wiki markdown from GitHub API
    # wiki URL format: https://github.com/owner/repo/wiki/Page-Name
    # raw content:     https://raw.githubusercontent.com/wiki/owner/repo/Page-Name.md
    wiki_match = re.match(
        r"https://github\.com/([^/]+/[^/]+)/wiki/(.+)", wiki_url
    )
    if wiki_match:
        repo = wiki_match.group(1)
        page = wiki_match.group(2)
        raw_url = f"https://raw.githubusercontent.com/wiki/{repo}/{page}.md"
        r = _get(raw_url)
        if r and len(r.text) > 100:
            return ReleaseNotes(
                source="spring_docs",
                content=r.text[:8000],
                url=wiki_url,
                versions_covered=[new_ver],
            )

    # Fallback: return the URL as a reference even if we can't fetch the content
    return ReleaseNotes(
        source="spring_docs",
        content=(
            f"Spring release notes are available at: {wiki_url}\n\n"
            f"This page covers all {minor}.x changes including migration guides, "
            f"deprecated APIs, and new features."
        ),
        url=wiki_url,
        versions_covered=[new_ver],
    )


# ── Maven entry point ─────────────────────────────────────────────────────────

def fetch_maven_release_notes(
        group_id: str,
        artifact_id: str,
        old_version: str,
        new_version: str,
) -> ReleaseNotes:
    """
    Full Maven release notes fetch pipeline:

    1. Spring wiki / docs page          (Spring ecosystem only)
    2. GitHub Releases                  (repo from known map or POM SCM tag)
    3. GitHub CHANGELOG.md              (same repo)
    4. GitHub tags + commit messages    (same repo)
    5. Maven Central POM + version list (synthetic summary)
    """
    coord = f"{group_id}:{artifact_id}"

    # ── Step 1: Spring ecosystem wiki ────────────────────────────────────────
    spring_notes = _fetch_spring_wiki(group_id, artifact_id, new_version)
    if spring_notes:
        return spring_notes

    # ── Step 2: Discover GitHub repo ─────────────────────────────────────────
    repo: Optional[str] = _lookup_known_repo(group_id, artifact_id)
    pom_meta: Optional[dict] = None

    if not repo:
        # Fetch POM from Maven Central for the new version to find SCM URL
        pom_meta = _fetch_maven_central_pom(group_id, artifact_id, new_version)
        if pom_meta:
            scm_url = pom_meta.get("scm_url") or pom_meta.get("url") or ""
            repo = _extract_github_repo(scm_url)

    # ── Step 3: GitHub Releases ───────────────────────────────────────────────
    if repo:
        gh_releases = _fetch_github_releases(repo, old_version, new_version)
        if gh_releases:
            return gh_releases

    # ── Step 4: GitHub CHANGELOG ──────────────────────────────────────────────
    if repo:
        changelog = _fetch_github_changelog(repo, new_version)
        if changelog:
            return changelog

    # ── Step 5: GitHub tags ───────────────────────────────────────────────────
    if repo:
        tag_notes = _fetch_github_tags_page(repo, new_version)
        if tag_notes:
            return tag_notes

    # ── Step 6: Maven Central synthetic summary ───────────────────────────────
    if not pom_meta:
        pom_meta = _fetch_maven_central_pom(group_id, artifact_id, new_version)

    return _build_maven_synthetic_notes(group_id, artifact_id, old_version, new_version, pom_meta)



# ── Public API ────────────────────────────────────────────────────────────────

def fetch_release_notes(
        package: str,
        old_version: str,
        new_version: str,
        ecosystem: str = "maven",
        group_id: str = "",
        artifact_id: str = "",
) -> ReleaseNotes:
    """
    Unified entry point for all ecosystems.

    For Maven artifacts pass group_id + artifact_id in addition to package
    (package = "groupId:artifactId" by convention from parser.py).
    """

    # ── Maven / Gradle ────────────────────────────────────────────────────────
    if ecosystem in ("maven", "gradle"):
        # Derive group_id / artifact_id from package if not explicitly passed
        if not group_id or not artifact_id:
            if ":" in package:
                group_id, artifact_id = package.split(":", 1)
            else:
                group_id, artifact_id = "", package

        return fetch_maven_release_notes(group_id, artifact_id, old_version, new_version)

    # Unknown ecosystem — return unavailable
    return ReleaseNotes(
        source="unavailable",
        content="Release notes could not be fetched — unsupported ecosystem.",
        url=None,
        versions_covered=[],
    )