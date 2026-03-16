"""Optional: install depguard as an editable package with `pip install -e .`"""
from setuptools import setup, find_packages

setup(
    name="depguard-ai",
    version="1.0.0",
    description="AI-powered dependency security & compatibility analyzer",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.31.0",
        "PyYAML>=6.0",
        "packaging>=23.0",
        "anthropic>=0.25.0",
        "flask>=3.0.0",
        "click>=8.1.7",
        "rich>=13.7.0",
        "ollama>=0.1.8",
        "openai>=1.12.0",
        "httpx>=0.27.0",
        "toml>=0.10.2",
    ],
    entry_points={
        "console_scripts": [
            "depguard=main:cli",
        ],
    },
)
