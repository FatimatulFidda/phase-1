# 📦 Create Models Module

## Purpose

The `models.py` file defines the **Todo dataclass** - the core data structure representing a single task. This is a pure data model with no dependencies on other modules.

---

## File to Create

**Path:** `src/todo_app/models.py`

---

## Complete Code

```python
"""
Todo Model
==========

Data model for Todo items with proper dataclass structure
for clean, type-safe task representation.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class Todo:
    """
    Represents a single Todo item with all its properties.
    
    Attributes:
        id: Unique identifier for the task (auto-generated UUID)
        title: The main title/name of the task
        description: Optional detailed description
        completed: Whether the task is marked as complete
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last modified
    """
    
    title: str
    description: str = ""
    completed: bool = False
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    def mark_complete(self) -> None:
        """Mark the task as complete."""
        self.completed = True
        self.updated_at = datetime.now()
    
    def mark_incomplete(self) -> None:
        """Mark the task as incomplete."""
        self.completed = False
        self.updated_at = datetime.now()
    
    def toggle_status(self) -> None:
        """Toggle the completion status of the task."""
        self.completed = not self.completed
        self.updated_at = datetime.now()
    
    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update task details.
        
        Args:
            title: New title for the task (optional)
            description: New description for the task (optional)
        """
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        self.updated_at = datetime.now()
    
    def to_dict(self) -> dict:
        """Convert the Todo to a dictionary for serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        """Create a Todo instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"])
        )
```

---

## Also Create: Package Init File

**Path:** `src/todo_app/__init__.py`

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

---

## Key Concepts Used

### 1. Python Dataclass

```python
from dataclasses import dataclass, field
```

**Why dataclass?**
- Auto-generates `__init__`, `__repr__`, `__eq__`
- Cleaner, more readable code
- Built-in support for default values
- Type hints integration

### 2. Default Factory Pattern

```python
id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
created_at: datetime = field(default_factory=datetime.now)
```

**Why `field(default_factory=...)`?**
- Creates a NEW value for each instance
- Prevents the "mutable default argument" bug
- UUID and datetime are different for each task

### 3. Serialization Methods

```python
def to_dict(self) -> dict:
    """For saving to JSON"""
    
@classmethod
def from_dict(cls, data: dict) -> "Todo":
    """For loading from JSON"""
```

**Why both methods?**
- `to_dict()` - Converts Python object → JSON-compatible dict
- `from_dict()` - Restores Python object from dict
- Uses `isoformat()` for datetime serialization

---

## Field Specifications

| Field | Type | Default | Notes |
|-------|------|---------|-------|
| `title` | `str` | Required | Main task name |
| `description` | `str` | `""` | Optional details |
| `completed` | `bool` | `False` | Completion status |
| `id` | `str` | Auto UUID | 8-character unique ID |
| `created_at` | `datetime` | Auto now | Creation timestamp |
| `updated_at` | `datetime` | Auto now | Last modification |

---

## Verification Test

After creating the files, run:

```bash
uv run python -c "
import sys
sys.path.insert(0, 'src')
from todo_app.models import Todo

# Create a test task
task = Todo(title='Test Task', description='This is a test')
print(f'✓ Created: {task.title}')
print(f'✓ ID: {task.id}')
print(f'✓ Completed: {task.completed}')

# Test toggle
task.toggle_status()
print(f'✓ After toggle: {task.completed}')

# Test serialization
data = task.to_dict()
print(f'✓ Serialized: {data}')

restored = Todo.from_dict(data)
print(f'✓ Restored: {restored.title}')
"
```

**Expected Output:**
```
✓ Created: Test Task
✓ ID: abc12345 (random)
✓ Completed: False
✓ After toggle: True
✓ Serialized: {...}
✓ Restored: Test Task
```

---

## ⚠️ Critical Notes

1. **Import order matters** - Standard library first, then third-party
2. **Type hints required** - All parameters and return types must be typed
3. **Docstrings required** - Every method needs a docstring
4. **ISO format for dates** - Use `isoformat()` for JSON compatibility
5. **8-char ID is sufficient** - Truncated UUID is unique enough for a todo app
