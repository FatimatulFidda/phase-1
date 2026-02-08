# 🚀 UV Package Manager Setup Guide

## What is UV?

**UV** is an extremely fast Python package and project manager written in Rust by Astral (creators of Ruff). It replaces:
- `pip` - for installing packages
- `venv/virtualenv` - for virtual environments
- `pip-tools` - for dependency resolution
- `poetry/pipenv` - for project management

### Key Benefits
- ⚡ 10-100x faster than pip
- 🔒 Automatic virtual environment management
- 📦 Lock file generation for reproducible builds
- 🐍 Python version management (like pyenv)

---

## 📥 Installation

### Windows (PowerShell)

```powershell
# Using the standalone installer (recommended)
irm https://astral.sh/uv/install.ps1 | iex

# OR using pip (if you already have Python)
pip install uv

# OR using winget
winget install astral-sh.uv
```

### macOS/Linux

```bash
# Using curl (recommended)
curl -LsSf https://astral.sh/uv/install.sh | sh

# OR using Homebrew
brew install uv

# OR using pip
pip install uv
```

### Verify Installation

```bash
uv --version
# Output: uv 0.x.x (or similar)
```

---

## 📋 Essential UV Commands

### ⚠️ IMPORTANT: Key Command Differences

| Traditional | UV Equivalent | 
|-------------|---------------|
| `pip install package` | `uv add package` |
| `pip uninstall package` | `uv remove package` |
| `pip install -r requirements.txt` | `uv pip install -r requirements.txt` |
| `python script.py` | `uv run script.py` |
| `python -m venv .venv` | (automatic, no command needed) |

---

## 🏗️ Project Initialization

### Create a New Project

```bash
# Navigate to your project parent directory
cd d:\web development\Hackathon-II-testing\Phase-I

# Initialize a new project
uv init todo-app

# This creates:
# - todo-app/
#   ├── main.py           (sample Python file)
#   ├── pyproject.toml    (project configuration)
#   ├── README.md         (documentation)
#   └── .python-version   (Python version specifier)
```

### Navigate to Project

```bash
cd todo-app
```

---

## 📦 Package Management

### Adding Dependencies

```bash
# Add a package (automatically creates .venv if needed)
uv add rich

# Add multiple packages
uv add rich requests

# Add a specific version
uv add "rich>=14.0.0"

# Add development dependencies
uv add --dev pytest black ruff
```

### What Happens When You Run `uv add`:

1. ✅ Creates `.venv/` virtual environment (if not exists)
2. ✅ Installs the package into `.venv/`
3. ✅ Updates `pyproject.toml` with the dependency
4. ✅ Updates/creates `uv.lock` with exact versions

### Removing Dependencies

```bash
uv remove rich
```

### Syncing Dependencies

```bash
# Install all dependencies from pyproject.toml
uv sync
```

---

## ▶️ Running Python Code

### Run a Python File

```bash
# ✅ CORRECT WAY
uv run main.py

# ❌ WRONG - Don't use this
python main.py
```

### Run with Arguments

```bash
uv run main.py --arg1 value1
```

### Run a Python Command

```bash
uv run python -c "print('Hello from UV!')"
```

### Run a Module

```bash
uv run python -m pytest
```

---

## 📄 pyproject.toml Structure

After running `uv init` and `uv add rich`, your `pyproject.toml` looks like:

```toml
[project]
name = "todo-app"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "rich>=14.3.0",
]
```

### Enhanced Version (Recommended)

```toml
[project]
name = "todo-app"
version = "1.0.0"
description = "A beautiful terminal-based Todo application"
readme = "README.md"
requires-python = ">=3.13"
authors = [
    {name = "Your Name", email = "your@email.com"}
]
keywords = ["todo", "task", "terminal", "cli", "rich"]
dependencies = [
    "rich>=14.3.0",
]

[project.scripts]
todo = "todo_app.ui:main"
```

---

## 🗂️ Project File Structure After UV Init

```
todo-app/
├── .git/                   # Git repository (auto-created)
├── .gitignore              # Git ignore rules
├── .python-version         # Contains: 3.13
├── .venv/                  # Virtual environment (auto-created on first uv add)
├── main.py                 # Sample entry point
├── pyproject.toml          # Project configuration
├── README.md               # Documentation
└── uv.lock                 # Dependency lock file
```

---

## 🔧 Useful UV Commands Reference

| Command | Description |
|---------|-------------|
| `uv init project-name` | Create new project |
| `uv add package` | Add dependency |
| `uv add --dev package` | Add dev dependency |
| `uv remove package` | Remove dependency |
| `uv sync` | Install all dependencies |
| `uv run file.py` | Run Python file |
| `uv run python -c "code"` | Run Python code |
| `uv lock` | Regenerate lock file |
| `uv tree` | Show dependency tree |
| `uv pip list` | List installed packages |
| `uv python list` | List available Python versions |
| `uv python install 3.13` | Install specific Python |

---

## ⚠️ Common Mistakes to Avoid

### ❌ Don't Do This

```bash
# Wrong: Using pip directly
pip install rich

# Wrong: Running Python directly
python main.py

# Wrong: Creating virtual env manually
python -m venv .venv
```

### ✅ Do This Instead

```bash
# Correct: Use uv add
uv add rich

# Correct: Use uv run
uv run main.py

# Correct: UV handles .venv automatically
# (no command needed)
```

---

## 📚 Resources

- **Official UV Documentation**: https://docs.astral.sh/uv/
- **UV GitHub Repository**: https://github.com/astral-sh/uv
- **UV Getting Started Guide**: https://docs.astral.sh/uv/getting-started/
- **UV CLI Reference**: https://docs.astral.sh/uv/reference/cli/

---

## ✅ Verification Checklist

Before proceeding, ensure:

- [ ] UV is installed (`uv --version` works)
- [ ] You understand `uv add` vs `pip install`
- [ ] You understand `uv run` vs `python`
- [ ] You know UV auto-creates virtual environments
