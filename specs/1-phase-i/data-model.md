# Data Model: Phase-I Todo App

## Todo Entity

### Structure
```python
@dataclass
class Todo:
    id: str                      # 8-character UUID, auto-generated
    title: str                   # Required string, max 200 chars
    description: str = ""        # Optional string, max 1000 chars
    completed: bool = False      # Boolean, default False
    created_at: datetime         # Auto-set on creation
    updated_at: datetime         # Updated on any modification
```

### Field Specifications

#### id
- **Type**: String (8-character alphanumeric)
- **Generation**: Auto-generated using UUID4 truncated to 8 characters
- **Uniqueness**: Guaranteed within the application scope
- **Immutable**: Cannot be changed after creation
- **Format**: Random hex string (e.g., "a1b2c3d4")

#### title
- **Type**: String
- **Required**: Yes
- **Constraints**:
  - Minimum length: 1 character
  - Maximum length: 200 characters
  - Cannot be empty or whitespace only
- **Validation**: Checked during creation and updates

#### description
- **Type**: String
- **Required**: No (optional)
- **Default**: Empty string ""
- **Constraints**: Maximum length of 1000 characters
- **Usage**: Optional details about the task

#### completed
- **Type**: Boolean
- **Default**: False
- **State**: Can be toggled between True/False
- **Behavior**: Updated when task completion status changes

#### created_at
- **Type**: datetime
- **Generation**: Automatically set to current time on creation
- **Immutable**: Cannot be changed after creation
- **Format**: ISO 8601 format for serialization

#### updated_at
- **Type**: datetime
- **Generation**: Automatically set to current time on creation and updates
- **Behavior**: Updated whenever any field changes
- **Format**: ISO 8601 format for serialization

### Entity Behaviors

#### Creation
- `id` and `created_at` are auto-generated
- `updated_at` is set to same value as `created_at`
- `completed` defaults to False
- `description` defaults to empty string
- `title` must be provided and valid

#### Modification
- `updated_at` is automatically updated when any field changes
- `created_at` remains unchanged
- `id` remains unchanged
- Validation applied to `title` and `description` on updates

#### Validation Rules
- Title must be at least 1 non-whitespace character
- Title must not exceed 200 characters
- Description must not exceed 1000 characters
- ID must be unique within the application context

## Todo Storage Schema

### JSON Format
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

### Schema Specifications

#### version
- **Purpose**: Schema version for future compatibility
- **Type**: String
- **Current Value**: "1.0"
- **Required**: Yes

#### tasks
- **Purpose**: Array of Todo objects
- **Type**: Array of Todo objects
- **Constraints**:
  - May be empty (for new users)
  - Maximum theoretical size limited by available disk space
  - Each item must conform to Todo entity structure

### Storage Location
- **Pattern**: `~/.todo_app/tasks.json`
- **Platform Variants**:
  - Windows: `C:\Users\<username>\.todo_app\tasks.json`
  - macOS: `/Users/<username>/.todo_app/tasks.json`
  - Linux: `/home/<username>/.todo_app/tasks.json`

### File Management
- Directory created automatically if missing
- File created automatically if missing
- Proper UTF-8 encoding enforced
- Atomic write operations preferred

## Relationship Models

### Todo-Manager Relationship
The Todo entity is consumed by the TodoManager which:
- Maintains a collection of Todo objects in memory
- Provides CRUD operations for the Todo collection
- Handles validation before persisting changes
- Coordinates with storage for persistence

### Todo-Storage Relationship
The Todo entity is serialized/deserialized by storage operations:
- `to_dict()` method converts Todo to JSON-serializable dictionary
- `from_dict()` class method reconstructs Todo from dictionary
- Both methods handle datetime serialization/deserialization
- Validation occurs during deserialization

## State Transitions

### Task Completion States
- **Initial State**: `completed = False`
- **Transition 1**: Mark Complete → `completed = True`
- **Transition 2**: Mark Incomplete → `completed = False`
- **Transition 3**: Toggle → Switch between True/False states

### Data Lifecycle
1. **Creation**: New Todo instantiated with required fields
2. **Active**: Todo exists in memory, available for operations
3. **Modified**: Todo updated, timestamps adjusted
4. **Persistence**: Todo saved to storage
5. **Deletion**: Todo removed from collection and storage