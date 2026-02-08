# 🏗️ Project Initialization

## Step-by-Step: Initialize the Todo App Project

### Step 1: Create Project Directory

```bash
# Navigate to your workspace
cd "d:\web development\Hackathon-II-testing\Phase-I"

# Initialize new UV project
uv init todo-app
```

**Expected Output:**
```
Initialized project `todo-app` at `D:\web development\Hackathon-II-testing\Phase-I\todo-app`
```

---

### Step 2: Navigate to Project

```bash
cd todo-app
```

---

### Step 3: Add Required Dependencies

```bash
# Add Rich library for beautiful terminal UI
uv add rich
```

**Expected Output:**
```
Using CPython 3.13.x
Creating virtual environment at: .venv
Resolved 4 packages in X.XXs
Installed 4 packages in X.XXs
 + markdown-it-py==x.x.x
 + mdurl==x.x.x
 + pygments==x.x.x
 + rich==14.x.x
```

---

### Step 4: Create Source Directory Structure

Create the following folder structure:

```bash
# Create src/todo_app directory
mkdir -p src/todo_app
```

Or on Windows PowerShell:
```powershell
New-Item -ItemType Directory -Path "src\todo_app" -Force
```

---

### Step 5: Verify Project Structure

Your project should now look like:

```
todo-app/
├── .git/
├── .gitignore
├── .python-version
├── .venv/
├── README.md
├── main.py
├── pyproject.toml
├── uv.lock
└── src/
    └── todo_app/
        (empty - we'll add files next)
```

---

### Step 6: Update pyproject.toml

Replace the contents of `pyproject.toml` with:

```toml
[project]
name = "todo-app"
version = "1.0.0"
description = "A beautiful terminal-based Todo application with rich UI"
readme = "README.md"
requires-python = ">=3.13"
authors = [
    {name = "Todo App Team", email = "todo@example.com"}
]
keywords = ["todo", "task", "terminal", "cli", "rich", "productivity"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Environment :: Console",
    "Intended Audience :: End Users/Desktop",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3.13",
    "Topic :: Utilities",
]
dependencies = [
    "rich>=14.3.0",
]

[project.scripts]
todo = "todo_app.ui:main"
```

---

### Step 7: Verify Dependencies Work

```bash
uv run python -c "from rich.console import Console; c = Console(); c.print('[bold green]✓ Rich is working![/]')"
```

**Expected Output:**
```
✓ Rich is working!
```

---

## ✅ Initialization Checklist

Before proceeding to the next step, verify:

- [ ] `uv init todo-app` completed successfully
- [ ] `uv add rich` installed Rich library
- [ ] `src/todo_app/` directory exists
- [ ] `pyproject.toml` is updated with full metadata
- [ ] Rich library test command works

---

## 📁 Files to Create Next

After initialization, you will create these files in order:

1. `src/todo_app/__init__.py` - Package initialization
2. `src/todo_app/models.py` - Todo dataclass
3. `src/todo_app/storage.py` - JSON persistence
4. `src/todo_app/manager.py` - Business logic
5. `src/todo_app/ui.py` - Terminal UI
6. `main.py` - Entry point (update existing)

---

## ⚠️ Important Notes

1. **Don't skip `uv add rich`** - This is essential for the beautiful UI
2. **Directory structure matters** - The `src/todo_app/` pattern is a Python best practice
3. **Test after each step** - Verify Rich works before continuing
