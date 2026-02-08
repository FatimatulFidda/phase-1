# API Contracts: Phase-I Todo App

## Core Task Operations

### Create Task
```
POST /tasks
```

#### Request
- **Content-Type**: application/json
- **Body**:
```json
{
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, 0-1000 chars)"
}
```

#### Response
- **Success (201)**: Created Todo object
```json
{
  "id": "8-char UUID string",
  "title": "string",
  "description": "string",
  "completed": false,
  "created_at": "ISO 8601 datetime",
  "updated_at": "ISO 8601 datetime"
}
```

- **Validation Error (400)**: Invalid input
```json
{
  "error": "string",
  "details": "validation specific details"
}
```

### Get All Tasks
```
GET /tasks
```

#### Response
- **Success (200)**: Array of all Todo objects
```json
[
  {
    "id": "8-char UUID string",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
]
```

### Get Pending Tasks
```
GET /tasks/pending
```

#### Response
- **Success (200)**: Array of pending Todo objects
```json
[
  {
    "id": "8-char UUID string",
    "title": "string",
    "description": "string",
    "completed": false,
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
]
```

### Get Completed Tasks
```
GET /tasks/completed
```

#### Response
- **Success (200)**: Array of completed Todo objects
```json
[
  {
    "id": "8-char UUID string",
    "title": "string",
    "description": "string",
    "completed": true,
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
]
```

### Update Task
```
PUT /tasks/{id}
```

#### Parameters
- **id**: 8-character UUID string (path parameter)

#### Request
- **Content-Type**: application/json
- **Body**:
```json
{
  "title": "string (optional, 1-200 chars)",
  "description": "string (optional, 0-1000 chars)"
}
```

#### Response
- **Success (200)**: Updated Todo object
```json
{
  "id": "8-char UUID string",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "created_at": "ISO 8601 datetime",
  "updated_at": "ISO 8601 datetime"
}
```

- **Not Found (404)**: Task with given ID not found
```json
{
  "error": "Task not found"
}
```

- **Validation Error (400)**: Invalid input
```json
{
  "error": "string",
  "details": "validation specific details"
}
```

### Toggle Task Completion
```
PATCH /tasks/{id}/toggle
```

#### Parameters
- **id**: 8-character UUID string (path parameter)

#### Response
- **Success (200)**: Updated Todo object with toggled completion status
```json
{
  "id": "8-char UUID string",
  "title": "string",
  "description": "string",
  "completed": "boolean (opposite of previous value)",
  "created_at": "ISO 8601 datetime",
  "updated_at": "ISO 8601 datetime"
}
```

- **Not Found (404)**: Task with given ID not found
```json
{
  "error": "Task not found"
}
```

### Delete Task
```
DELETE /tasks/{id}
```

#### Parameters
- **id**: 8-character UUID string (path parameter)

#### Response
- **Success (200)**: Deletion confirmation
```json
{
  "message": "Task deleted successfully"
}
```

- **Not Found (404)**: Task with given ID not found
```json
{
  "error": "Task not found"
}
```

### Clear Completed Tasks
```
DELETE /tasks/completed
```

#### Response
- **Success (200)**: Clear completion confirmation
```json
{
  "message": "string indicating number of tasks cleared",
  "count": "number of tasks cleared"
}
```

## Error Handling Contracts

### Common Error Responses
All operations may return generic server errors:

- **Internal Server Error (500)**:
```json
{
  "error": "Internal server error",
  "details": "error details"
}
```

### Validation Error Patterns
- **Missing Required Field**:
```json
{
  "error": "Validation failed",
  "details": {
    "field": "reason"
  }
}
```

### Task Not Found Pattern
- **Resource Not Found**:
```json
{
  "error": "Task not found",
  "details": "No task with ID {id} exists"
}
```

## Response Status Codes Summary

| Operation | Success | Validation Error | Not Found | Server Error |
|-----------|---------|------------------|-----------|--------------|
| POST /tasks | 201 | 400 | N/A | 500 |
| GET /tasks | 200 | N/A | N/A | 500 |
| GET /tasks/pending | 200 | N/A | N/A | 500 |
| GET /tasks/completed | 200 | N/A | N/A | 500 |
| PUT /tasks/{id} | 200 | 400 | 404 | 500 |
| PATCH /tasks/{id}/toggle | 200 | N/A | 404 | 500 |
| DELETE /tasks/{id} | 200 | N/A | 404 | 500 |
| DELETE /tasks/completed | 200 | N/A | N/A | 500 |

## Data Validation Contracts

### Input Constraints
- **ID**: 8-character alphanumeric string, case-insensitive
- **Title**: 1-200 characters, cannot be empty or whitespace-only
- **Description**: 0-1000 characters, may be empty
- **Completion**: Boolean value only (true/false)
- **Timestamps**: ISO 8601 formatted datetime strings only

### Field Immutability
- **created_at**: Set on creation, never modified
- **id**: Set on creation, never modified
- **All other fields**: Modifiable according to operation contracts