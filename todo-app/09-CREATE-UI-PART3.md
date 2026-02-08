# 🎨 Create UI Module - Part 3: Tasks Display

## Section 3: Display Tasks Table

Add these methods to the `TodoUI` class:

```python
    def display_tasks_table(self, todos: List[Todo], title: str = "Your Tasks") -> None:
        """Display tasks in a beautiful table."""
        if not todos:
            self.console.print(Panel(
                Align.center(Text(f"\n📁 No tasks found!\n", style=f"italic {COLORS['muted']}")),
                title=f"[bold {COLORS['info']}]{title}[/]",
                border_style=COLORS['muted'], box=box.ROUNDED
            ))
            return
        
        table = Table(
            title=f"[bold {COLORS['primary']}]{ICONS['list']} {title}[/]",
            box=box.ROUNDED,
            border_style=COLORS['secondary'],
            header_style=f"bold {COLORS['primary']}",
            expand=True,
        )
        
        table.add_column("Status", justify="center", width=8)
        table.add_column("ID", style=f"bold {COLORS['info']}", justify="center", width=10)
        table.add_column("Title", style=f"bold {COLORS['text']}", min_width=20)
        table.add_column("Description", style=COLORS['dim'], min_width=25)
        table.add_column("Created", style=COLORS['muted'], justify="center", width=12)
        
        for todo in todos:
            if todo.completed:
                status = f"[bold {COLORS['success']}]{ICONS['complete']}[/]"
                title_style = f"strike {COLORS['muted']}"
            else:
                status = f"[bold {COLORS['warning']}]{ICONS['incomplete']}[/]"
                title_style = f"bold {COLORS['text']}"
            
            desc = todo.description if todo.description else "—"
            if len(desc) > 40:
                desc = desc[:37] + "..."
            
            table.add_row(
                status,
                f"[bold cyan]{todo.id}[/]",
                f"[{title_style}]{todo.title}[/]",
                desc,
                todo.created_at.strftime("%b %d, %H:%M"),
            )
        
        self.console.print(table)
        self.console.print()
    
    def display_success(self, message: str) -> None:
        self.console.print(Panel(
            Align.center(Text(message, style=f"bold {COLORS['success']}")),
            border_style=COLORS['success'], box=box.ROUNDED
        ))
    
    def display_error(self, message: str) -> None:
        self.console.print(Panel(
            Align.center(Text(f"{ICONS['cross']} {message}", style=f"bold {COLORS['danger']}")),
            border_style=COLORS['danger'], box=box.ROUNDED
        ))
    
    def display_info(self, message: str) -> None:
        self.console.print(Panel(
            Align.center(Text(message, style=f"bold {COLORS['info']}")),
            border_style=COLORS['info'], box=box.ROUNDED
        ))
```

---

## Key Table Patterns

### Creating a Table
```python
table = Table(
    title="Title",           # Table title
    box=box.ROUNDED,         # Border style
    border_style="blue",     # Border color
    header_style="bold",     # Header text style
    expand=True,             # Fill terminal width
)
```

### Adding Columns
```python
table.add_column("Name", justify="center", width=10)
table.add_column("Description", min_width=20)
```

### Adding Rows
```python
table.add_row("value1", "value2", "value3")
```

### Strikethrough for Completed
```python
style = "strike gray"  # Crossed out text
```
