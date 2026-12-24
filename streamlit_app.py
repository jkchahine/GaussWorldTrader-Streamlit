"""Root entrypoint for Streamlit Community Cloud deployment.

Runs the full Gauss World Trader dashboard (`src/ui/dashboard.py`).
For an offline preview without API keys, set the main file path to
`examples/dashboard_preview.py` instead.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ui.dashboard import main  # noqa: E402

main()
