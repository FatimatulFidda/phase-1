# 💾 Create Storage Module

## Purpose

The `storage.py` file handles **persistence** - saving tasks to a JSON file and loading them back. This layer abstracts file I/O from the rest of the application.

---

## File to Create

**Path:** `src/todo_app/storage.py`

---

## Complete Code

```python
"""
Todo Storage Manager
====================

Handles persistence of Todo items to a JSON file,
providing save and load functionality for task data.
"""

import json
import os
from pathlib import Path
from typing import List, Optional

from .models import Todo


# Default storage location in user's home directory
DEFAULT_STORAGE_FILE = Path.home() / ".todo_app" / "tasks.json"


class TodoStorage:
    """
    Manages the persistence of Todo items to a JSON file.
    
    This class handles:
    - Creating storage directory if needed
    - Saving tasks to JSON
    - Loading tasks from JSON
    - Error handling for file operations
    """
    
    def __init__(self, storage_path: Optional[Path] = None):
        """
        Initialize the storage manager.
        
        Args:
            storage_path: Custom path for the storage file.
                         Defaults to ~/.todo_app/tasks.json
        """
        self.storage_path = storage_path or DEFAULT_STORAGE_FILE
        self._ensure_storage_directory()
    
    def _ensure_storage_directory(self) -> None:
        """Create the storage directory if it doesn't exist."""
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
    
    def save(self, todos: List[Todo]) -> bool:
        """
        Save all todos to the storage file.
        
        Args:
            todos: List of Todo items to save
            
        Returns:
            True if save was successful, False otherwise
        """
        try:
            data = {
                "version": "1.0",
                "tasks": [todo.to_dict() for todo in todos]
            }
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except (IOError, OSError) as e:
            print(f"Error saving tasks: {e}")
            return False
    
    def load(self) -> List[Todo]:
        """
        Load all todos from the storage file.
        
        Returns:
            List of Todo items from storage, or empty list if file doesn't exist
        """
        if not self.storage_path.exists():
            return []
        
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            tasks_data = data.get("tasks", [])
            return [Todo.from_dict(task) for task in tasks_data]
        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading tasks: {e}")
            return []
    
    def clear(self) -> bool:
        """
        Clear all stored tasks.
        
        Returns:
            True if clear was successful, False otherwise
        """
        try:
            if self.storage_path.exists():
                self.storage_path.unlink()
            return True
        except OSError as e:
            print(f"Error clearing tasks: {e}")
            return False
```

---

## Key Concepts Used

### 1. Path Handling with `pathlib`

```python
from pathlib import Path

DEFAULT_STORAGE_FILE = Path.home() / ".todo_app" / "tasks.json"
```

**Why `pathlib.Path`?**
- Cross-platform compatibility (Windows, Mac, Linux)
- Cleaner syntax with `/` operator
- Object-oriented file path handling
- `Path.home()` returns user's home directory

### 2. Default Storage Location

```
Windows: C:\Users\<username>\.todo_app\tasks.json
macOS:   /Users/<username>/.todo_app/tasks.json
Linux:   /home/<username>/.todo_app/tasks.json
```

### 3. JSON File Format

```json
{
  "version": "1.0",
  "tasks": [
    {
      "id": "abc12345",
      "title": "Task title",
      "description": "Description",
      "completed": false,
      "created_at": "2025-01-24T23:00:00",
      "updated_at": "2025-01-24T23:00:00"
    }
  ]
}
```

**Why include `"version"`?**
- Supports future format migrations
- Can detect and upgrade old data files

### 4. Error Handling

```python
except (IOError, OSError) as e:
    print(f"Error saving tasks: {e}")
    return False
```

**Why catch both?**
- `IOError` - File read/write errors
- `OSError` - File system errors (permissions, disk full)
- `json.JSONDecodeError` - Corrupted JSON

---

## Storage Patterns

### Pattern 1: Auto-Create Directory

```python
def _ensure_storage_directory(self) -> None:
    self.storage_path.parent.mkdir(parents=True, exist_ok=True)
```

- `parents=True` - Creates parent directories if needed
- `exist_ok=True` - Doesn't error if directory exists

### Pattern 2: Check Before Load

```python
if not self.storage_path.exists():
    return []
```

- Returns empty list if file doesn't exist
- Allows app to start fresh on first run

### Pattern 3: Pretty JSON Output

```python
json.dump(data, f, indent=2, ensure_ascii=False)
```

- `indent=2` - Human-readable formatting
- `ensure_ascii=False` - Supports unicode characters

---

## Verification Test

After creating the file, run:

```bash
uv run python -c "
import sys
sys.path.insert(0, 'src')
from todo_app.models import Todo
from todo_app.storage import TodoStorage
from pathlib import Path

# Use a temp file for testing
storage = TodoStorage(Path('./test_tasks.json'))

# Create and save tasks
tasks = [
    Todo(title='Task 1', description='First task'),
    Todo(title='Task 2', description='Second task'),
]

print('✓ Saving tasks...')
storage.save(tasks)

print('✓ Loading tasks...')
loaded = storage.load()
for t in loaded:
    print(f'  - {t.title}')

# Cleanup
storage.clear()
print('✓ Storage test passed!')
"
```

**Expected Output:**
```
✓ Saving tasks...
✓ Loading tasks...
  - Task 1
  - Task 2
✓ Storage test passed!
```

---

## Module Dependencies

```
storage.py
    └── models.py (imports Todo class)
```

---

## ⚠️ Critical Notes

1. **Always use `encoding="utf-8"`** - Prevents encoding issues on Windows
2. **Use `Path` not string concatenation** - Cross-platform compatibility
3. **Handle file not existing** - Return empty list, don't crash
4. **Graceful error handling** - Print error message, return False/empty
5. **Version field in JSON** - Allows future data migrations
