"""
LLM provider factory for DepGuard AI.

This file is the __init__.py for the `llm` package.
It uses only absolute imports (no leading dots) so it works whether the package
is imported as `llm` (when sys.path includes the project root) or discovered
via any other mechanism.
"""

from __future__ import annotations
import sys
import os
from pathlib import Path
from typing import TYPE_CHECKING

# Hard-guarantee the project root is on sys.path before any sub-imports.
# This file lives at <project_root>/llm/__init__.py, so parent = project root.
_PKG_ROOT = Path(__file__).resolve().parent.parent
if str(_PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(_PKG_ROOT))

# Now safe to do absolute imports from sibling packages
from llm.base import BaseLLMProvider  # noqa: E402

__all__ = ["create_provider", "BaseLLMProvider"]


def create_provider(config: dict) -> BaseLLMProvider:
    """
    Instantiate the LLM backend specified in *config*.

    config dict shape (mirrors config.yaml → llm section):
        {
            "provider": "ollama",   # ollama | lmstudio | llamacpp | claude
            "ollama":   { "model": "mistral", "base_url": "...", "timeout": 120 },
            "lmstudio": { ... },
            "llamacpp": { ... },
            "claude":   { ... },
        }
    """
    provider_name = (config.get("provider") or "ollama").lower().strip()

    if provider_name == "ollama":
        from llm.ollama_provider import OllamaProvider
        cfg = config.get("ollama") or {}
        return OllamaProvider(
            model=cfg.get("model", "mistral"),
            base_url=cfg.get("base_url", "http://localhost:11434"),
            timeout=int(cfg.get("timeout", 120)),
        )

    if provider_name == "lmstudio":
        from llm.lmstudio_provider import LMStudioProvider
        cfg = config.get("lmstudio") or {}
        return LMStudioProvider(
            base_url=cfg.get("base_url", "http://localhost:1234/v1"),
            model=cfg.get("model", "local-model"),
            timeout=int(cfg.get("timeout", 120)),
        )

    if provider_name == "llamacpp":
        from llm.lmstudio_provider import LlamaCppProvider
        cfg = config.get("llamacpp") or {}
        return LlamaCppProvider(
            base_url=cfg.get("base_url", "http://localhost:8080/v1"),
            model=cfg.get("model", "local-model"),
            timeout=int(cfg.get("timeout", 120)),
        )

    if provider_name == "claude":
        from llm.claude_provider import ClaudeProvider
        cfg = config.get("claude") or {}
        return ClaudeProvider(
            model=cfg.get("model", "claude-sonnet-4-20250514"),
            max_tokens=int(cfg.get("max_tokens", 4096)),
        )

    raise ValueError(
        f"Unknown LLM provider: {provider_name!r}. "
        f"Valid options: ollama, lmstudio, llamacpp, claude"
    )
