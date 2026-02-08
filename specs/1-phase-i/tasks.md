# Implementation Tasks: Phase-I Todo App

## Feature Overview
Create a beautiful, modern terminal-based Todo application using Python with the UV package manager. The app will have a stunning visual interface using the Rich library and follow clean code architecture with MVC-like pattern.

## Implementation Strategy
This plan follows an incremental approach with a focus on delivering a complete, functional MVP first. Each user story builds upon the foundational components to create an independently testable increment.

**MVP Scope**: US1 (Primary user scenario with core CRUD operations) forms the minimum viable product that demonstrates all core functionality.

## Phase 1: Setup and Project Infrastructure

### Goals
- Establish project structure following Python best practices
- Configure UV package manager with proper dependencies
- Set up basic development environment

### Tasks
- [X] T001 Create project structure with `uv init todo-app` in project directory
- [X] T002 Create source directory structure: `src/todo_app/`
- [X] T003 Update pyproject.toml with proper metadata and dependencies for Python 3.13+ and Rich
- [X] T004 Add Rich library dependency using `uv add rich`
- [X] T005 Create initial src/todo_app/__init__.py with package metadata

## Phase 2: Foundational Components

### Goals
- Implement the core data model (Todo entity)
- Create persistent storage layer with JSON handling
- Build business logic manager layer
- These components block all user stories and must be completed first

### Tasks
- [X] T006 [P] Implement Todo dataclass model in src/todo_app/models.py with id, title, description, completed, timestamps
- [X] T007 [P] Implement serialization methods (to_dict/from_dict) in Todo model
- [X] T008 [P] Implement validation methods in Todo model (title validation, etc.)
- [X] T009 [P] Implement TodoStorage class in src/todo_app/storage.py for JSON persistence
- [X] T010 [P] Implement save() method in TodoStorage to write tasks to JSON
- [X] T011 [P] Implement load() method in TodoStorage to read tasks from JSON
- [X] T012 [P] Implement file management and error handling in TodoStorage
- [X] T013 [P] Implement TodoManager class in src/todo_app/manager.py
- [X] T014 [P] Implement core CRUD methods in TodoManager (add_task, get_task_by_id, etc.)
- [X] T015 [P] Implement business logic validation in TodoManager (title validation, etc.)
- [X] T016 [P] Implement dependency injection for storage in TodoManager
- [X] T017 [P] Implement helper methods in TodoManager (get_task_count, etc.)

## Phase 3: [US1] Primary User Scenario - Core CRUD Operations

### User Story Goal
User can add, view, update, delete, and mark tasks as complete/incomplete with a beautiful terminal interface

### Independent Test Criteria
- User can run the application and see the main menu
- User can add a new task with title and optional description
- User can view all tasks in a formatted table with status indicators
- User can update task title and/or description by ID
- User can delete a task by its unique ID
- User can toggle task completion status (complete/incomplete)

### Tasks
- [X] T018 [P] [US1] Implement rich color constants and icon mapping in ui.py
- [X] T019 [US1] Implement TodoUI class with console initialization
- [X] T020 [US1] Implement display_header() method with ASCII logo and stats bar
- [X] T021 [US1] Implement display_menu() method with colorful options
- [X] T022 [US1] Implement display_tasks_table() method with color-coded status indicators
- [X] T023 [US1] Implement display_success/error/info helper methods
- [X] T024 [US1] Implement user input handlers (get_menu_choice, get_task_input, etc.)
- [X] T025 [US1] Implement action_add_task() method to handle task creation
- [X] T026 [US1] Implement action_view_all_tasks() method to display all tasks
- [X] T027 [US1] Implement action_update_task() method to modify tasks
- [X] T028 [US1] Implement action_delete_task() method to remove tasks
- [X] T029 [US1] Implement action_toggle_complete() method to change completion status
- [X] T030 [US1] Implement main application loop in run() method
- [X] T031 [US1] Implement proper error handling in main loop
- [X] T032 [US1] Update main.py to properly initialize and run the UI

## Phase 4: [US2] Secondary Scenarios - Advanced Task Views

### User Story Goal
User can filter tasks to view pending tasks only, completed tasks only, and bulk delete completed tasks

### Independent Test Criteria
- User can view pending tasks only
- User can view completed tasks only
- User can clear all completed tasks at once
- All views properly reflect filtered data

### Tasks
- [X] T033 [US2] Implement action_view_pending() method to show only incomplete tasks
- [X] T034 [US2] Implement action_view_completed() method to show only complete tasks
- [X] T035 [US2] Implement action_clear_completed() method to bulk delete completed tasks
- [X] T036 [US2] Test filtering functionality works correctly
- [X] T037 [US2] Ensure proper confirmation prompts for bulk operations

## Phase 5: [US3] Edge Case Handling and Robustness

### User Story Goal
Application handles edge cases gracefully: empty task lists, invalid inputs, missing dependencies

### Independent Test Criteria
- Proper handling of empty task list scenarios
- Validation and error messages for invalid task ID entry
- Validation and error messages for empty title scenarios
- Graceful handling of missing dependencies or file system issues

### Tasks
- [X] T038 [US3] Implement proper empty list handling in display methods
- [X] T039 [US3] Add validation for task ID existence in all operations
- [X] T040 [US3] Add validation for empty title in create/update operations
- [X] T041 [US3] Implement comprehensive error handling for file I/O issues
- [X] T042 [US3] Add validation for input lengths (title, description limits)
- [X] T043 [US3] Test all error handling paths manually

## Phase 6: Polish and Cross-Cutting Concerns

### Goals
- Enhance user experience with polished UI elements
- Implement cross-cutting quality improvements
- Prepare for deployment and distribution

### Tasks
- [X] T044 Improve UI aesthetics with consistent color scheme and formatting
- [X] T045 Implement clear_screen() functionality for better UX
- [X] T046 Add goodbye message and graceful exit handling
- [X] T047 Implement consistent error messages across all operations
- [X] T048 Add keyboard interrupt handling (Ctrl+C)
- [X] T049 Optimize performance for large task lists
- [X] T050 Document the application usage in README.md

## Dependencies Between User Stories

1. **US1 depends on**: Phase 1 (setup) and Phase 2 (foundational components)
2. **US2 depends on**: US1 (requires UI framework to be established)
3. **US3 depends on**: US1 (requires basic functionality to enhance)

## Parallel Execution Opportunities

**Within each phase**, the following tasks can be executed in parallel:
- Phase 1: T001-T005 can be partially parallelized after initial setup
- Phase 2: T006-T017 can be parallelized by file/component (models, storage, manager)
- US1: T018-T032 can be parallelized by UI components and actions
- US2: T033-T037 can be parallelized as they're independent view operations
- US3: T038-T043 can be parallelized as they're independent error handling scenarios

## Implementation Priority

1. **Phase 1 & 2**: Must complete before any user story can begin
2. **US1**: Highest priority - core functionality
3. **US2**: Medium priority - enhances usability
4. **US3**: Lower priority - robustness improvements
5. **Phase 6**: Final polish - can be done in parallel with other phases

## Quality Gates

- Each phase must have independently testable functionality
- Core CRUD operations (US1) must be fully functional before moving to US2
- Error handling (US3) should be validated through manual testing
- UI consistency and aesthetics (Phase 6) should be validated visually