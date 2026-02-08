# 🚀 Create Main Entry Point

## Purpose

The `main.py` file is the entry point that users run with `uv run main.py`.

---

## File: `main.py` (in project root)

```python
#!/usr/bin/env python3
"""
Todo App - A Beautiful Terminal-Based Task Manager
===================================================

Run with: uv run main.py

Features:
    - Add tasks with title and description
    - View all tasks with status indicators
    - Update task details
    - Delete tasks by ID
    - Mark tasks as complete/incomplete
    - Beautiful, colorful terminal interface
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from todo_app.ui import TodoUI, main


if __name__ == "__main__":
    main()
```

---

## Why sys.path.insert?

```python
sys.path.insert(0, str(Path(__file__).parent / "src"))
```

Because we're using a `src/` layout:
- Python doesn't automatically find `src/todo_app`
- This adds `src/` to the import path
- Now `from todo_app.ui import ...` works

---

## Alternative: Package Install

If you configured `pyproject.toml` with `[project.scripts]`:

```toml
[project.scripts]
todo = "todo_app.ui:main"
```

Then you could also run:
```bash
uv run todo
```

But `uv run main.py` is simpler for development.

---

## Run the Application

```bash
# Navigate to project directory
cd todo-app

# Run the app!
uv run main.py
```

---

## Expected Behavior

1. **Screen clears** and shows ASCII logo
2. **Stats bar** shows task counts
3. **Menu** displays numbered options
4. **Prompt** asks for choice
5. **Actions** are performed based on choice
6. **Loop continues** until user presses 0 or Ctrl+C
