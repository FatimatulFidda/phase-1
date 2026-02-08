# 🎨 Create UI Module - Part 4: Input & Actions

## Section 4: User Input Handlers

Add these methods to the `TodoUI` class:

```python
    def get_menu_choice(self) -> str:
        return Prompt.ask(
            f"[bold {COLORS['secondary']}]{ICONS['arrow']} Enter choice[/]",
            choices=["0", "1", "2", "3", "4", "5", "6", "7", "8"],
            default="2"
        )
    
    def get_task_input(self) -> tuple[str, str]:
        self.console.print(Panel(
            f"[bold {COLORS['info']}]{ICONS['plus']} Create New Task[/]",
            border_style=COLORS['info'], box=box.ROUNDED
        ))
        title = Prompt.ask(f"[bold {COLORS['primary']}]Task title[/]")
        description = Prompt.ask(f"[{COLORS['dim']}]Description (optional)[/]", default="")
        return title, description
    
    def get_task_id(self, action: str = "select") -> str:
        return Prompt.ask(f"[bold {COLORS['secondary']}]Enter task ID to {action}[/]")
    
    def confirm_action(self, message: str) -> bool:
        return Confirm.ask(f"[bold {COLORS['warning']}]{message}[/]", default=False)
    
    def wait_for_key(self) -> None:
        self.console.print()
        Prompt.ask(f"[{COLORS['dim']}]Press Enter to continue...[/]", default="")
```

---

## Section 5: Action Handlers

```python
    def action_add_task(self) -> None:
        title, description = self.get_task_input()
        if not title.strip():
            self.display_error("Title cannot be empty!")
            return
        todo = self.manager.add_task(title.strip(), description.strip())
        self.display_success(f"{ICONS['sparkle']} Task '{todo.title}' added!")
    
    def action_view_all_tasks(self) -> None:
        self.display_tasks_table(self.manager.get_all_tasks(), "All Tasks")
    
    def action_view_pending(self) -> None:
        self.display_tasks_table(self.manager.get_pending_tasks(), "Pending Tasks")
    
    def action_view_completed(self) -> None:
        self.display_tasks_table(self.manager.get_completed_tasks(), "Completed Tasks")
    
    def action_update_task(self) -> None:
        self.action_view_all_tasks()
        if not self.manager.get_all_tasks():
            return
        task_id = self.get_task_id("update")
        todo = self.manager.get_task_by_id(task_id)
        if not todo:
            self.display_error(f"Task '{task_id}' not found!")
            return
        new_title = Prompt.ask("New title", default=todo.title)
        new_desc = Prompt.ask("New description", default=todo.description)
        success, msg = self.manager.update_task(task_id, new_title, new_desc)
        self.display_success(msg) if success else self.display_error(msg)
    
    def action_delete_task(self) -> None:
        self.action_view_all_tasks()
        if not self.manager.get_all_tasks():
            return
        task_id = self.get_task_id("delete")
        todo = self.manager.get_task_by_id(task_id)
        if not todo:
            self.display_error(f"Task '{task_id}' not found!")
            return
        if self.confirm_action(f"Delete '{todo.title}'?"):
            success, msg = self.manager.delete_task(task_id)
            self.display_success(msg) if success else self.display_error(msg)
        else:
            self.display_info("Cancelled.")
    
    def action_toggle_complete(self) -> None:
        self.action_view_all_tasks()
        if not self.manager.get_all_tasks():
            return
        task_id = self.get_task_id("toggle")
        success, msg = self.manager.toggle_task(task_id)
        self.display_success(msg) if success else self.display_error(msg)
    
    def action_clear_completed(self) -> None:
        completed = self.manager.get_completed_tasks()
        if not completed:
            self.display_info("No completed tasks to clear!")
            return
        if self.confirm_action(f"Clear {len(completed)} completed task(s)?"):
            success, msg = self.manager.clear_completed_tasks()
            self.display_success(msg) if success else self.display_error(msg)
```

---

## Rich Prompt Patterns

### Basic Input
```python
name = Prompt.ask("Enter name")
```

### With Default Value
```python
name = Prompt.ask("Enter name", default="John")
```

### With Choices
```python
choice = Prompt.ask("Pick", choices=["a", "b", "c"])
```

### Yes/No Confirmation
```python
if Confirm.ask("Are you sure?", default=False):
    # proceed
```
