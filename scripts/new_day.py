"""Generate a structured daily CampusX 100 Days of ML notebook and update PROGRESS_LOG.md.

Usage:
    python scripts/new_day.py 15 "Working with CSV"
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = WORKSPACE_ROOT / "campusx_100_days"
PROGRESS_LOG_PATH = WORKSPACE_ROOT / "PROGRESS_LOG.md"


def slugify(text: str) -> str:
    """Convert a topic name into a clean lowercase filename slug."""
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return slug or "notes"


def build_notebook_dict(day: int, topic: str, today_str: str) -> dict:
    """Create a 4-section CampusX study notebook bound to the ml-astro kernel."""
    return {
        "cells": [
            {
                "cell_type": "markdown",
                "id": "header-cell",
                "metadata": {},
                "source": [
                    f"# Day {day:02d} — {topic}\n",
                    f"**Date:** {today_str} | **Course:** CampusX 100 Days of ML\n",
                ],
            },
            {
                "cell_type": "markdown",
                "id": "section-1-md",
                "metadata": {},
                "source": [
                    "## 1. Concept Notes\n",
                    "- What problem does this concept solve?\n",
                    "- Intuition / math in your own words:\n",
                    "- Connection to Astronomy or Drone Computer Vision:\n",
                ],
            },
            {
                "cell_type": "markdown",
                "id": "section-2-md",
                "metadata": {},
                "source": [
                    "## 2. Code Along\n",
                    "Write the code yourself while following the lecture (avoid copy-pasting).\n",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "id": "section-2-code",
                "metadata": {},
                "outputs": [],
                "source": [
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "\n",
                    "# Your code-along experiments here\n",
                ],
            },
            {
                "cell_type": "markdown",
                "id": "section-3-md",
                "metadata": {},
                "source": [
                    "## 3. Break It / Experiment\n",
                    "Change a hyperparameter, edge case, or input shape on purpose to see what breaks and why.\n",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "id": "section-3-code",
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Try breaking an assumption or testing on a real dataset (e.g., data/raw/kepler_koi.csv)\n",
                ],
            },
            {
                "cell_type": "markdown",
                "id": "section-4-md",
                "metadata": {},
                "source": [
                    "## 4. Key Takeaways & Doubts\n",
                    "- **One-line summary (copy to `PROGRESS_LOG.md`):** \n",
                    "- **Open doubts to ask my Senior ML Mentor:** \n",
                ],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3.11 (ml-astro)",
                "language": "python",
                "name": "ml-astro",
            },
            "language_info": {
                "name": "python",
                "version": "3.11",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def append_progress_row(day: int, today_str: str, topic: str, rel_nb_path: str) -> None:
    """Append a new entry to PROGRESS_LOG.md (creating the header if missing)."""
    if not PROGRESS_LOG_PATH.exists():
        PROGRESS_LOG_PATH.write_text(
            "# CampusX 100 Days of ML — Progress Log\n\n"
            "Use `python scripts/new_day.py <day> \"<topic>\"` to generate a new daily notebook and automatically append a row here.\n\n"
            "| Day | Date | Topic | Notebook Link | Key Takeaway | Git Pushed? |\n"
            "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
            encoding="utf-8",
        )

    safe_topic = topic.replace("|", "\\|")
    row = f"| Day {day:02d} | {today_str} | {safe_topic} | [{Path(rel_nb_path).name}]({rel_nb_path}) | _TODO: Add 1-line takeaway_ | No |\n"
    existing = PROGRESS_LOG_PATH.read_text(encoding="utf-8")
    if rel_nb_path in existing:
        print(f"PROGRESS_LOG.md already contains an entry for {rel_nb_path}; skipping duplicate row.")
        return

    separator = "" if existing.endswith("\n") else "\n"
    PROGRESS_LOG_PATH.write_text(existing + separator + row, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new CampusX 100 Days of ML daily notebook and log it in PROGRESS_LOG.md."
    )
    parser.add_argument("day", type=int, help="Day number (e.g., 15)")
    parser.add_argument("topic", type=str, help='Topic title (e.g., "Working with CSV")')
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the notebook if it already exists.",
    )
    args = parser.parse_args()

    if args.day < 1:
        print("Error: day must be >= 1.", file=sys.stderr)
        return 1

    NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)
    slug = slugify(args.topic)
    nb_filename = f"day_{args.day:02d}_{slug}.ipynb"
    nb_path = NOTEBOOKS_DIR / nb_filename
    rel_nb_path = f"campusx_100_days/{nb_filename}"
    today_str = date.today().isoformat()

    if nb_path.exists() and not args.force:
        print(f"Notebook already exists: {nb_path}\nPass --force if you really want to overwrite it.")
        return 1

    nb_dict = build_notebook_dict(args.day, args.topic, today_str)
    nb_path.write_text(json.dumps(nb_dict, indent=1) + "\n", encoding="utf-8")
    append_progress_row(args.day, today_str, args.topic, rel_nb_path)

    print(f"Created notebook : {nb_path}")
    print(f"Updated log      : {PROGRESS_LOG_PATH}")
    print(f"Next step        : Open {rel_nb_path} in JupyterLab and start taking notes!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
