"""LM Studio / llama.cpp OpenAI-compatible provider."""

from __future__ import annotations
from llm.base import BaseLLMProvider


class LMStudioProvider(BaseLLMProvider):
    def __init__(
        self,
        base_url: str = "http://localhost:1234/v1",
        model: str = "local-model",
        timeout: int = 120,
    ):
        self.base_url = base_url
        self.model = model
        self.timeout = timeout

    def _call_llm(self, system: str, user: str) -> str:
        try:
            from openai import OpenAI
            client = OpenAI(base_url=self.base_url, api_key="not-needed")
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                max_tokens=2048,
                timeout=self.timeout,
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            return f"**BREAKING CHANGES:** No\n**REASONING:** LLM unavailable: {e}\n**KEY CHANGES:** N/A\n**MIGRATION GUIDE:** N/A\n**BEFORE/AFTER EXAMPLES:** N/A\n**RECOMMENDATION:** REVIEW\n**JUSTIFICATION:** Could not reach LM Studio at {self.base_url}."


class LlamaCppProvider(LMStudioProvider):
    """llama.cpp server — identical to LM Studio (both OpenAI-compat)."""
    pass
