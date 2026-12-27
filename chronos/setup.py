
from setuptools import setup, find_packages

setup(
    name="chronos-audit",
    version="1.0.0",
    description="A Python CLI tool for file timestamp auditing",
    author="Chronos Project",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "chronos=chronos.cli:main",
        ],
    },
)
