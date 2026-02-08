# 📋 Project Overview: Terminal-Based Todo App

## 🎯 Project Goal

Build a **beautiful, modern terminal-based Todo application** using Python with the UV package manager. The app must have a stunning visual interface using the Rich library and follow clean code architecture.

---

## 📌 Key Requirements

### Functional Requirements

| Feature | Description | Priority |
|---------|-------------|----------|
| Add Task | Create a new task with title and optional description | ✅ Required |
| View Tasks | Display all tasks in a formatted table with status indicators | ✅ Required |
| Update Task | Modify task title and/or description by ID | ✅ Required |
| Delete Task | Remove a task by its unique ID | ✅ Required |
| Mark Complete/Incomplete | Toggle task completion status | ✅ Required |
| Persistent Storage | Save tasks to JSON file, auto-load on startup | ✅ Required |
| View Pending Only | Filter to show only incomplete tasks | ⭐ Bonus |
| View Completed Only | Filter to show only complete tasks | ⭐ Bonus |
| Clear Completed | Bulk delete all completed tasks | ⭐ Bonus |

### Non-Functional Requirements

| Requirement | Specification |
|-------------|---------------|
| **UI Quality** | Must be visually stunning with colors, panels, tables |
| **Package Manager** | Must use UV (not pip, not poetry) |
| **Python Version** | Python 3.13+ |
| **Architecture** | Clean separation of concerns (MVC-like pattern) |
| **Code Quality** | Type hints, docstrings, clean code principles |
| **Data Persistence** | JSON file in user's home directory |

---

## 🛠️ Technology Stack

### MUST USE ✅

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Core language | 3.13+ |
| **UV** | Package manager | Latest |
| **Rich** | Terminal UI library | 14.x+ |

### DO NOT USE ❌

| Technology | Reason |
|------------|--------|
| `pip install` | Use `uv add` instead |
| `python filename.py` | Use `uv run filename.py` instead |
| `venv` or `virtualenv` | UV handles this automatically |
| Tkinter/PyQt | This is a terminal-only app |
| SQLite/Database | Use simple JSON file storage |
| Click/Typer | Not needed; use Rich's built-in prompts |

---

## 📁 Target Project Structure

```
todo-app/
├── main.py                 # Entry point (run with: uv run main.py)
├── pyproject.toml          # UV project configuration
├── README.md               # Project documentation
├── uv.lock                 # Auto-generated lock file
├── .python-version         # Python version file
├── .gitignore              # Git ignore rules
└── src/
    └── todo_app/
        ├── __init__.py     # Package initialization
        ├── models.py       # Todo dataclass model
        ├── storage.py      # JSON file persistence
        ├── manager.py      # Business logic (CRUD)
        └── ui.py           # Rich terminal interface
```

---

## 🎨 Design Specifications

### Color Palette

```python
COLORS = {
    "primary": "#7C3AED",       # Purple - main accent
    "secondary": "#06B6D4",     # Cyan - secondary accent
    "success": "#10B981",       # Green - completed tasks
    "warning": "#F59E0B",       # Amber - pending tasks
    "danger": "#EF4444",        # Red - delete/errors
    "info": "#3B82F6",          # Blue - information
    "muted": "#6B7280",         # Gray - dimmed text
}
```

### Status Indicators

- ✓ (checkmark) - Completed tasks (green)
- ○ (circle) - Pending tasks (amber)

### UI Components

1. **Header**: ASCII art logo with gradient styling
2. **Stats Bar**: Shows Total / Completed / Pending counts
3. **Menu**: Grid layout with numbered options
4. **Task Table**: Rounded borders, color-coded rows
5. **Panels**: For messages, task details, confirmations

---

## 📊 Data Schema

### Todo Model (Python dataclass)

```python
@dataclass
class Todo:
    title: str                    # Required
    description: str = ""         # Optional
    completed: bool = False       # Default: incomplete
    id: str = uuid[:8]            # Auto-generated 8-char ID
    created_at: datetime          # Auto-set on creation
    updated_at: datetime          # Updated on any modification
```

### JSON Storage Format

```json
{
  "version": "1.0",
  "tasks": [
    {
      "id": "abc12345",
      "title": "Task title",
      "description": "Optional description",
      "completed": false,
      "created_at": "2025-01-24T23:00:00",
      "updated_at": "2025-01-24T23:00:00"
    }
  ]
}
```

### Storage Location

```
~/.todo_app/tasks.json
```

---

## 📋 Implementation Order

Follow these files in order:

1. `02-UV-SETUP.md` - UV installation and commands
2. `03-PROJECT-INIT.md` - Initialize project with UV
3. `04-CREATE-MODELS.md` - Create Todo dataclass
4. `05-CREATE-STORAGE.md` - Create persistence layer
5. `06-CREATE-MANAGER.md` - Create business logic
6. `07-CREATE-UI.md` - Create Rich terminal interface
7. `08-CREATE-MAIN.md` - Create entry point
8. `09-FINAL-TOUCHES.md` - README and testing

---

## ⚠️ Critical Notes for AI

1. **Always use UV commands** - Never use `pip` or `python` directly
2. **Rich library is essential** - This provides the beautiful UI
3. **Type hints everywhere** - Makes code maintainable
4. **Docstrings required** - Every class and function needs documentation
5. **Test imports before proceeding** - Verify each module works
6. **Path handling** - Use `pathlib.Path` for cross-platform compatibility
