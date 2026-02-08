# Quickstart Guide: Phase-I Todo App

## Prerequisites

### System Requirements
- **Operating System**: Windows, macOS, or Linux
- **Python Version**: 3.13 or higher
- **Package Manager**: UV (latest version)
- **Disk Space**: At least 100MB free space
- **Memory**: 512MB RAM minimum

### Environment Setup
Verify prerequisites are met:

```bash
# Check Python version (must be 3.13+)
python --version
# Or
python3 --version

# Check if UV is installed
uv --version
```

If UV is not installed, follow installation instructions:
- **Windows**: `winget install astral-sh.uv` or `pip install uv`
- **macOS**: `brew install uv` or `pip install uv`
- **Linux**: Install via package manager or `pip install uv`

## Installation

### 1. Clone or Create Project
```bash
# Navigate to your development directory
cd /path/to/your/workspace

# Create new project (if starting fresh)
uv init todo-app
cd todo-app
```

### 2. Install Dependencies
```bash
# Add Rich library for terminal UI
uv add rich

# Verify installation
uv run python -c "from rich.console import Console; print('Rich is installed successfully')"
```

### 3. Set Up Project Structure
```bash
# Create source directory structure
mkdir -p src/todo_app
```

### 4. Configure pyproject.toml
Update your `pyproject.toml` file with the following:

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

## Project Structure

After setup, your project should look like:

```
todo-app/
├── main.py                 # Entry point
├── pyproject.toml          # Project configuration
├── README.md               # Documentation
├── uv.lock                 # Dependency lock file
└── src/
    └── todo_app/
        ├── __init__.py     # Package initialization
        ├── models.py       # Todo data model
        ├── storage.py      # Data persistence
        ├── manager.py      # Business logic
        └── ui.py           # Terminal interface
```

## Development Setup

### 1. Create Required Files

#### Create src/todo_app/__init__.py
```python
"""
Todo App - A Beautiful Terminal-Based Task Manager
=================================================

A modern, elegant terminal application for managing your daily tasks
with rich formatting, beautiful UI, and intuitive interactions.

Author: Todo App Team
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Todo App Team"
```

#### Create src/todo_app/models.py
(Contains the Todo dataclass as specified in the data model)

#### Create src/todo_app/storage.py
(Contains the TodoStorage class for JSON persistence)

#### Create src/todo_app/manager.py
(Contains the TodoManager class with business logic)

#### Create src/todo_app/ui.py
(Contains the TodoUI class with Rich-based interface)

#### Update main.py
```python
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
```

## Running the Application

### Development Mode
```bash
# Run the application
uv run main.py

# Or if you configured the project script:
uv run todo
```

### Production Mode
```bash
# Install in development mode
uv sync

# Run the application
uv run main.py
```

## Basic Usage

### Starting the App
1. Run `uv run main.py`
2. The app will display an ASCII logo and stats bar
3. A menu with numbered options will appear
4. Select options by entering the corresponding number

### Available Commands
- **1**: Add new task (title + description)
- **2**: View all tasks
- **3**: Update existing task
- **4**: Delete a task
- **5**: Toggle task completion status
- **6**: View pending tasks only
- **7**: View completed tasks only
- **8**: Clear all completed tasks
- **0**: Exit the application

### Navigation
- Use number keys to select menu options
- Follow prompts for additional input
- Press Enter to continue after notifications
- Use Ctrl+C to exit at any time

## Common Tasks

### Adding a Task
1. Press `1` or select "Add"
2. Enter a title for the task
3. Optionally enter a description
4. The task will be saved automatically

### Viewing Tasks
1. Press `2` to view all tasks
2. Press `6` to view only pending tasks
3. Press `7` to view only completed tasks
4. Tasks are displayed in a color-coded table

### Updating a Task
1. Press `3` to enter update mode
2. The app will show all tasks
3. Enter the ID of the task you want to update
4. Enter new title and description when prompted

### Deleting a Task
1. Press `4` to enter delete mode
2. The app will show all tasks
3. Enter the ID of the task you want to delete
4. Confirm the deletion when prompted

## Troubleshooting

### Common Issues

#### "Command not found: uv"
- Install UV package manager using the installation instructions above
- Verify UV is in your system PATH

#### "ModuleNotFoundError: No module named 'rich'"
- Run `uv add rich` to install Rich library
- Verify installation with `uv run python -c "import rich"`

#### "Permission denied" when saving tasks
- Check if the `~/.todo_app/` directory is writable
- Verify you have appropriate file system permissions

#### "No color/emoji support" in terminal
- Use a modern terminal (Windows Terminal, iTerm2, etc.)
- Some legacy terminals may not support all Rich features

### Verification Commands
```bash
# Test Rich installation
uv run python -c "from rich.console import Console; Console().print('[bold green]Rich works![/]')"

# Test basic imports
uv run python -c "
import sys; sys.path.insert(0, 'src')
from todo_app.models import Todo
from todo_app.storage import TodoStorage
from todo_app.manager import TodoManager
from todo_app.ui import TodoUI
print('All modules imported successfully!')
"

# Test application startup
uv run main.py
```

## Development Commands

### Managing Dependencies
```bash
# Add new dependencies
uv add package-name

# Remove dependencies
uv remove package-name

# Sync dependencies from pyproject.toml
uv sync

# Show dependency tree
uv tree
```

### Running in Different Environments
```bash
# Run with specific Python version
uv python install 3.13
uv run main.py

# Create isolated environment for testing
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

## Next Steps

After successful setup:
1. Run the application to verify installation
2. Add your first task to test functionality
3. Explore all available features
4. Refer to the full documentation for advanced usage