# ⚠️ Critical Rules & Best Practices

## DO's ✅

### UV Package Manager
```bash
✅ uv init project-name     # Create project
✅ uv add package-name      # Install package
✅ uv run script.py         # Run Python file
✅ uv sync                   # Install all deps
```

### Python Code
```python
✅ Use type hints: def func(x: str) -> int:
✅ Use dataclasses for data models
✅ Use pathlib.Path for file paths
✅ Use docstrings for all functions/classes
✅ Use encoding="utf-8" for file I/O
```

### Rich Library
```python
✅ from rich.console import Console
✅ from rich.table import Table
✅ from rich.panel import Panel
✅ from rich.prompt import Prompt, Confirm
```

---

## DON'Ts ❌

### UV Package Manager
```bash
❌ pip install package       # Use uv add instead
❌ python script.py          # Use uv run instead
❌ python -m venv .venv      # UV does this automatically
❌ poetry add / pipenv install  # Use UV only
```

### Python Code
```python
❌ os.path.join()            # Use pathlib.Path / operator
❌ open() without encoding   # Always specify encoding="utf-8"
❌ Mutable default args      # Use field(default_factory=...)
❌ No type hints             # Always add them
❌ No docstrings             # Always document
```

### Rich Library
```python
❌ print()                   # Use console.print() instead
❌ input()                   # Use Prompt.ask() instead
```

---

## Architecture Pattern

```
┌─────────────┐
│    UI       │  ← User interaction (Rich)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Manager   │  ← Business logic (CRUD)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Storage   │  ← Persistence (JSON)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Models    │  ← Data structures (dataclass)
└─────────────┘
```

---

## File Creation Order

**MUST follow this order:**

1. `__init__.py` - Package marker
2. `models.py` - No dependencies
3. `storage.py` - Depends on models
4. `manager.py` - Depends on models + storage
5. `ui.py` - Depends on models + manager
6. `main.py` - Depends on ui

---

## Quick Reference Card

| Task | Command |
|------|---------|
| Create project | `uv init todo-app` |
| Add Rich | `uv add rich` |
| Run app | `uv run main.py` |
| List packages | `uv pip list` |
| Show deps | `uv tree` |
