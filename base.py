"""Abstract base class for LLM providers — with ecosystem-aware prompting."""
# NOTE: No relative imports in this file — it must be importable standalone.
from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional
import re


# ── Ecosystem-specific system prompts ─────────────────────────────────────────

_SYSTEM_PROMPT_BASE = """You are DepGuard, an expert software dependency analyst and security engineer \
specialising in {ecosystem_label} projects.

You analyze dependency upgrade release notes and reason about:
- Whether the upgrade contains breaking API changes
- What behavior changes developers must be aware of
- Migration steps with concrete before/after {lang_label} code examples
- Whether changes are passive (safe to upgrade) or require code modifications

Rules:
- Always be SPECIFIC. Reference actual class names, method names, annotations,
  config keys, or property names mentioned in the release notes.
- If release notes mention a migration guide URL, reference it explicitly.
- If release notes are unavailable, reason from the version delta and your
  knowledge of the package's history.
- For MAJOR version bumps always assume breaking changes until proven otherwise.
- Return ONLY the structured response below — no preamble, no extra commentary.

Format your response EXACTLY as follows (keep every header, in this order):

**BREAKING CHANGES:** Yes / No
**REASONING:** <2-4 sentences explaining why or why not>

**KEY CHANGES:**
- <change 1 — be specific, name the class/method/config>
- <change 2>
- <change 3 — add as many as relevant>

**MIGRATION GUIDE:**
<numbered step-by-step instructions referencing exact API names>

**BEFORE/AFTER EXAMPLES:**
```{code_lang}
// Before ({old_token})
<concrete old code using real class/method names>

// After ({new_token})
<concrete new code using real class/method names>
```

**RECOMMENDATION:** UPGRADE / HOLD / REVIEW
**JUSTIFICATION:** <one paragraph — reference specific CVEs or breaking changes>"""


# ── Per-ecosystem known breaking change hints ──────────────────────────────────
# These are injected into the user prompt so the LLM doesn't have to guess.

_BREAKING_HINTS: dict[str, dict[str, str]] = {
    # Spring Boot
    "org.springframework.boot:spring-boot-starter-web": {
        "2->3": (
            "Spring Boot 3.x requires Java 17+. "
            "javax.* packages renamed to jakarta.* (e.g. javax.servlet → jakarta.servlet, "
            "javax.persistence → jakarta.persistence). "
            "spring.factories replaced by @AutoConfiguration and imports in META-INF/spring/. "
            "HttpSecurity lambda DSL is now mandatory — method chaining without lambdas is removed. "
            "WebSecurityConfigurerAdapter is removed — extend SecurityFilterChain beans instead."
        ),
    },
    "org.springframework.boot:spring-boot-starter-security": {
        "2->3": (
            "WebSecurityConfigurerAdapter removed. "
            "Use @Bean SecurityFilterChain instead. "
            "antMatchers() replaced by requestMatchers(). "
            "authorizeRequests() replaced by authorizeHttpRequests()."
        ),
    },
    "org.springframework.boot:spring-boot-starter-data-jpa": {
        "2->3": (
            "javax.persistence.* → jakarta.persistence.*. "
            "Hibernate 6.x: GenerationType.SEQUENCE is now the default for @GeneratedValue. "
            "HibernateJpaVendorAdapter auto-configures differently."
        ),
    },
    # Jackson
    "com.fasterxml.jackson.core:jackson-databind": {
        "2.11->2.12": (
            "Default typing disabled by default for security. "
            "MapperBuilder replaces ObjectMapper constructor in some patterns."
        ),
        "2.12->2.13": "Java 8 date/time module auto-registered.",
        "2.13->2.14": (
            "JsonNode.with() / withArray() signature changes. "
            "StreamReadConstraints introduced — max string/number length limits enforced by default."
        ),
        "2.14->2.15": (
            "StreamReadConstraints max values lowered. "
            "DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES behavior tightened."
        ),
    },
    # Apache Commons Lang
    "org.apache.commons:commons-lang3": {
        "3.11->3.12": "StopWatch reworked — formatTime() output format changed.",
        "3.12->3.13": "StringUtils minor additions; no breaking changes expected.",
    },
    # Hibernate
    "org.hibernate.orm:hibernate-core": {
        "5->6": (
            "javax.persistence → jakarta.persistence. "
            "HQL/JPQL parser rewritten — some queries need adjustment. "
            "SessionFactory.getCurrentSession() behaviour changed. "
            "Criteria API fully revamped."
        ),
    },
    # Mockito
    "org.mockito:mockito-core": {
        "4->5": (
            "Java 11 minimum. "
            "MockitoJUnitRunner replaced by MockitoExtension for JUnit 5. "
            "Inline mock maker now default."
        ),
    },
}


def _get_breaking_hints(package: str, old_version: str, new_version: str) -> str:
    """Return known breaking-change hints for a package version range."""
    hints = _BREAKING_HINTS.get(package, {})
    if not hints:
        return ""

    # Try major version transition first (e.g. "2->3")
    try:
        old_major = old_version.split(".")[0]
        new_major = new_version.split(".")[0]
        key = f"{old_major}->{new_major}"
        if key in hints:
            return hints[key]
    except Exception:
        pass

    # Try minor transition (e.g. "2.14->2.15")
    try:
        old_minor = ".".join(old_version.split(".")[:2])
        new_minor = ".".join(new_version.split(".")[:2])
        key = f"{old_minor}->{new_minor}"
        if key in hints:
            return hints[key]
    except Exception:
        pass

    return ""


# ── Ecosystem metadata ─────────────────────────────────────────────────────────

_ECOSYSTEM_META: dict[str, dict] = {
    "maven": {
        "ecosystem_label": "Java/Maven",
        "lang_label":      "Java",
        "code_lang":       "java",
        "old_token":       "old version",
        "new_token":       "new version",
    },
    "gradle": {
        "ecosystem_label": "Java/Gradle",
        "lang_label":      "Java",
        "code_lang":       "java",
        "old_token":       "old version",
        "new_token":       "new version",
    },
}


def _build_system_prompt(ecosystem: str) -> str:
    meta = _ECOSYSTEM_META.get(ecosystem, _ECOSYSTEM_META["maven"])
    return _SYSTEM_PROMPT_BASE.format(**meta)


# ── Response dataclass & parser ────────────────────────────────────────────────

@dataclass
class LLMResponse:
    raw_text: str
    breaking_changes: bool
    reasoning: str
    key_changes: str
    migration_guide: str
    code_examples: str
    recommendation: str    # UPGRADE | HOLD | REVIEW
    justification: str


def parse_llm_response(text: str) -> LLMResponse:
    """Parse the structured LLM response into an LLMResponse dataclass."""

    def extract(pattern: str, default: str = "") -> str:
        m = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        return m.group(1).strip() if m else default

    breaking_raw = extract(r"\*\*BREAKING CHANGES:\*\*\s*(.+?)(?:\n|$)")
    breaking = breaking_raw.lower().startswith("yes")

    reasoning    = extract(r"\*\*REASONING:\*\*\s*(.+?)(?=\*\*KEY CHANGES)", "No reasoning provided.")
    key_changes  = extract(r"\*\*KEY CHANGES:\*\*\s*(.+?)(?=\*\*MIGRATION GUIDE)", "No key changes listed.")
    migration    = extract(r"\*\*MIGRATION GUIDE:\*\*\s*(.+?)(?=\*\*BEFORE/AFTER)", "No migration guide provided.")
    examples     = extract(r"\*\*BEFORE/AFTER EXAMPLES:\*\*\s*(.+?)(?=\*\*RECOMMENDATION)", "No examples provided.")
    recommendation = extract(r"\*\*RECOMMENDATION:\*\*\s*(UPGRADE|HOLD|REVIEW)", "REVIEW")
    justification  = extract(r"\*\*JUSTIFICATION:\*\*\s*(.+?)$", "No justification provided.")

    return LLMResponse(
        raw_text=text,
        breaking_changes=breaking,
        reasoning=reasoning,
        key_changes=key_changes,
        migration_guide=migration,
        code_examples=examples,
        recommendation=(recommendation.upper() if recommendation else "REVIEW"),
        justification=justification,
    )


# ── Base provider ──────────────────────────────────────────────────────────────

class BaseLLMProvider(ABC):
    """Abstract interface for all LLM backends."""

    def build_user_prompt(
            self,
            package: str,
            old_version: str,
            new_version: str,
            upgrade_type: str,
            release_notes: str,
            ecosystem: str = "maven",
            group_id: str = "",
            artifact_id: str = "",
    ) -> str:
        meta = _ECOSYSTEM_META.get(ecosystem, _ECOSYSTEM_META["maven"])
        hints = _get_breaking_hints(package, old_version, new_version)

        # For Maven, show groupId:artifactId explicitly
        if ecosystem in ("maven", "gradle") and group_id and artifact_id:
            pkg_display = (
                f"{package}\n"
                f"**Group ID:** {group_id}\n"
                f"**Artifact ID:** {artifact_id}"
            )
        else:
            pkg_display = package

        hints_block = ""
        if hints:
            hints_block = f"""
**Known breaking change context for this version range:**
{hints}

"""

        return f"""Analyze this {meta['ecosystem_label']} dependency upgrade and provide \
a detailed {meta['lang_label']} migration guide.

**Package:** {pkg_display}
**Version change:** {old_version} → {new_version}
**Upgrade type:** {upgrade_type}
**Ecosystem:** {meta['ecosystem_label']}
{hints_block}
**Release Notes / Changelog:**
---
{release_notes[:7000]}
---

Your analysis MUST include concrete {meta['lang_label']} code examples \
(real class names, annotations, config properties — not pseudocode).
Focus especially on: renamed classes, changed annotations, new required \
configuration, and removed APIs."""

    @abstractmethod
    def _call_llm(self, system: str, user: str) -> str:
        """Make the actual LLM API call and return raw text."""
        ...

    def analyze(
            self,
            package: str,
            old_version: str,
            new_version: str,
            upgrade_type: str,
            release_notes: str,
            ecosystem: str = "maven",
            group_id: str = "",
            artifact_id: str = "",
    ) -> LLMResponse:
        system_prompt = _build_system_prompt(ecosystem)
        user_prompt = self.build_user_prompt(
            package, old_version, new_version, upgrade_type,
            release_notes, ecosystem, group_id, artifact_id,
        )
        raw = self._call_llm(system_prompt, user_prompt)
        return parse_llm_response(raw)