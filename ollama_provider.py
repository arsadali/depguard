"""Ollama local LLM provider."""

from __future__ import annotations
from typing import Optional
from llm.base import BaseLLMProvider


class OllamaProvider(BaseLLMProvider):
    def __init__(self, model: str = "mistral", base_url: str = "http://localhost:11434", timeout: int = 120):
        self.model = model
        self.base_url = base_url
        self.timeout = timeout

    def _call_llm(self, system: str, user: str) -> str:
        try:
            import ollama
            client = ollama.Client(host=self.base_url)
            response = client.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                options={"num_predict": 2048},
            )
            return response["message"]["content"]
        except ImportError:
            # Fallback to raw HTTP if ollama package not installed
            return self._call_http(system, user)
        except Exception as e:
            return f"**BREAKING CHANGES:** No\n**REASONING:** LLM unavailable: {e}\n**KEY CHANGES:** N/A\n**MIGRATION GUIDE:** N/A\n**BEFORE/AFTER EXAMPLES:** N/A\n**RECOMMENDATION:** REVIEW\n**JUSTIFICATION:** Could not reach Ollama. Start Ollama and try again."

    def _call_http(self, system: str, user: str) -> str:
        import requests
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "stream": False,
        }
        r = requests.post(
            f"{self.base_url}/api/chat",
            json=payload,
            timeout=self.timeout,
        )
        r.raise_for_status()
        return r.json()["message"]["content"]
