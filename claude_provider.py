"""Anthropic Claude API provider (cloud fallback)."""

from __future__ import annotations
import os
from llm.base import BaseLLMProvider


class ClaudeProvider(BaseLLMProvider):
    def __init__(self, model: str = "claude-sonnet-4-20250514", max_tokens: int = 4096):
        self.model = model
        self.max_tokens = max_tokens

    def _call_llm(self, system: str, user: str) -> str:
        try:
            import anthropic
            api_key = os.environ.get("ANTHROPIC_API_KEY", "")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY environment variable not set")

            client = anthropic.Anthropic(api_key=api_key)
            message = client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system,
                messages=[{"role": "user", "content": user}],
            )
            return message.content[0].text
        except Exception as e:
            return f"**BREAKING CHANGES:** No\n**REASONING:** Claude API unavailable: {e}\n**KEY CHANGES:** N/A\n**MIGRATION GUIDE:** N/A\n**BEFORE/AFTER EXAMPLES:** N/A\n**RECOMMENDATION:** REVIEW\n**JUSTIFICATION:** Claude API error. Check ANTHROPIC_API_KEY."
