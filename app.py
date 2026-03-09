"""
Top-level entrypoints for the AI Financial Advisor project.

This file offers convenience commands for running the backend Flask API
and the Streamlit dashboard. In practice you will typically run them
in separate terminals:

    # Terminal 1 - Backend
    python -m backend.api

    # Terminal 2 - Frontend
    streamlit run frontend/dashboard.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def run_backend() -> None:
    subprocess.run([sys.executable, "-m", "backend.api"], check=True)


def run_frontend() -> None:
    dashboard_path = Path(__file__).parent / "frontend" / "dashboard.py"
    subprocess.run(["streamlit", "run", str(dashboard_path)], check=True)


if __name__ == "__main__":
    print(
        "This project uses separate front-end and back-end processes.\n"
        "Run them from your terminal, for example:\n\n"
        "  python -m backend.api\n"
        "  streamlit run frontend/dashboard.py\n"
    )

