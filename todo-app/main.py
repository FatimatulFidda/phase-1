#!/usr/bin/env python3
"""
Todo App - A Beautiful Terminal-Based Task Manager
===================================================

Run with: uv run main.py
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from todo_app.ui import main


if __name__ == "__main__":
    main()
