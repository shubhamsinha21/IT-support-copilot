# Automating the creation of Main folder structure for the project

from pathlib import Path

# Current working directory
root = Path(".")

# Folders to create

folders = [
    "app/api",
    "app/core",
    "app/rag",
    "app/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]

# Files to create

files = [
    "app/main.py",
    "ingest_sample_kb.py",
    "run.py",
]

# Create folders
