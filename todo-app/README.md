# Todo App - A Beautiful Terminal-Based Task Manager

A modern, elegant terminal application for managing your daily tasks with rich formatting, beautiful UI, and intuitive interactions.

## Features

- ✨ Beautiful terminal interface using Rich library
- 📝 Add, view, update, and delete tasks
- 🎯 Mark tasks as complete/incomplete
- 🔍 Filter tasks (pending, completed)
- 🧹 Clear completed tasks
- 💾 Persistent JSON storage
- 🎨 Colorful, intuitive UI with emoji support

## Requirements

- Python 3.13+
- UV package manager (recommended) or pip

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd todo-app
```

2. Install dependencies using UV (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install rich
```

## Usage

Run the application:
```bash
python main.py
```

## Features

- **Add Tasks**: Create new tasks with title and optional description
- **View Tasks**: See all tasks in a beautifully formatted table
- **Update Tasks**: Modify existing task details
- **Delete Tasks**: Remove tasks by ID
- **Toggle Completion**: Mark tasks as complete/incomplete
- **Filter Tasks**: View pending or completed tasks separately
- **Clear Completed**: Bulk delete all completed tasks

## Controls

- `1` - Add new task
- `2` - View all tasks
- `3` - Update task
- `4` - Delete task
- `5` - Toggle task completion
- `6` - View pending tasks
- `7` - View completed tasks
- `8` - Clear completed tasks
- `0` - Exit

## Data Storage

Tasks are automatically saved to `~/.todo_app/tasks.json` and loaded on startup.

## Architecture

The application follows a clean MVC-like architecture:
- **Models**: Data structures using Python dataclasses
- **Storage**: JSON persistence layer
- **Manager**: Business logic layer
- **UI**: Rich-based terminal interface

## Contributing

Contributions are welcome! Please submit a pull request or open an issue to discuss changes.

## License

MIT