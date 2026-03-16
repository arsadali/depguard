"""pytest configuration — ensures the project root is on sys.path."""
import sys
from pathlib import Path

# Insert project root so that `from llm import ...`, `from core import ...`
# work correctly during test runs regardless of where pytest is invoked from.
sys.path.insert(0, str(Path(__file__).resolve().parent))
