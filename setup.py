from setuptools import setup, find_packages

setup(
    name="universal-ai-songwriter",
    version="2.4.0",
    description="Universal AI Songwriter (UAS) v2.4 - Professional Language, Musical, Creative & Real-World Validation Edition",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "uas=uas.cli.main:main",
        ],
    },
)
