# 🎨 Create UI Module - Part 1: Setup & Theme

## Purpose

The `ui.py` is the largest file - it creates the **beautiful terminal interface** using Rich library.

---

## File: `src/todo_app/ui.py`

This file is split into sections for clarity. Create it as ONE complete file.

---

## Section 1: Imports & Theme Configuration

```python
"""
Todo App UI - Beautiful terminal interface using Rich library.
"""

import os
from datetime import datetime
from typing import Optional, List

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich import box
from rich.align import Align

from .models import Todo
from .manager import TodoManager


# ═══════════════════════════════════════════════════════════════
# THEME CONFIGURATION
# ═══════════════════════════════════════════════════════════════

COLORS = {
    "primary": "#7C3AED",       # Purple
    "secondary": "#06B6D4",     # Cyan
    "success": "#10B981",       # Green
    "warning": "#F59E0B",       # Amber
    "danger": "#EF4444",        # Red
    "info": "#3B82F6",          # Blue
    "muted": "#6B7280",         # Gray
    "accent": "#EC4899",        # Pink
    "text": "#E5E7EB",          # Light gray
    "dim": "#9CA3AF",           # Dimmed
}

ICONS = {
    "complete": "✓",
    "incomplete": "○",
    "sparkle": "✨",
    "check_mark": "✅",
    "cross": "❌",
    "clock": "⏰",
    "pencil": "✏️",
    "trash": "🗑️",
    "plus": "➕",
    "list": "📋",
    "target": "🎯",
    "rocket": "🚀",
    "wave": "👋",
    "arrow": "→",
}
```

---

## Rich Library Key Components

| Component | Import | Purpose |
|-----------|--------|---------|
| `Console` | `rich.console` | Main interface for printing |
| `Table` | `rich.table` | Beautiful formatted tables |
| `Panel` | `rich.panel` | Bordered content boxes |
| `Text` | `rich.text` | Styled text with colors |
| `Prompt` | `rich.prompt` | User input with styling |
| `Confirm` | `rich.prompt` | Yes/No confirmations |
| `box` | `rich` | Border styles (ROUNDED, DOUBLE) |
| `Align` | `rich.align` | Center/right alignment |

---

## Rich Markup Syntax

```python
# Bold text
"[bold]Bold text[/bold]"

# Colored text
"[green]Green text[/green]"
"[#7C3AED]Custom hex color[/]"

# Combined styles
"[bold green]Bold and green[/]"

# Using variables
f"[bold {COLORS['success']}]Success![/]"
```

---

## Resources for Rich Library

- **Documentation**: https://rich.readthedocs.io/
- **GitHub**: https://github.com/Textualize/rich
- **Tables Guide**: https://rich.readthedocs.io/en/stable/tables.html
- **Panels Guide**: https://rich.readthedocs.io/en/stable/panel.html
- **Prompt Guide**: https://rich.readthedocs.io/en/stable/prompt.html
