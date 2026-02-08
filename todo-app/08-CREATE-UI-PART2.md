# 🎨 Create UI Module - Part 2: TodoUI Class

## Section 2: Main Class & Display Methods

Add this after the theme configuration:

```python
class TodoUI:
    """Beautiful terminal UI for the Todo application."""
    
    def __init__(self, manager: Optional[TodoManager] = None):
        self.console = Console()
        self.manager = manager or TodoManager()
    
    def clear_screen(self) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self) -> None:
        """Display ASCII logo and stats."""
        logo = """
╔══════════════════════════════════════════════════════════════════════╗
║     ████████╗ ██████╗ ██████╗  ██████╗      █████╗ ██████╗ ██████╗   ║
║     ╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗    ██╔══██╗██╔══██╗██╔══██╗  ║
║        ██║   ██║   ██║██║  ██║██║   ██║    ███████║██████╔╝██████╔╝  ║
║        ██║   ██║   ██║██║  ██║██║   ██║    ██╔══██║██╔═══╝ ██╔═══╝   ║
║        ██║   ╚██████╔╝██████╔╝╚██████╔╝    ██║  ██║██║     ██║       ║
║        ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═╝       ║
╚══════════════════════════════════════════════════════════════════════╝"""
        
        self.console.print(Text(logo, style=f"bold {COLORS['primary']}"), justify="center")
        
        # Stats bar
        total, completed, pending = self.manager.get_task_count()
        stats = Text()
        stats.append(f"  {ICONS['target']} Total: ", style=f"bold {COLORS['text']}")
        stats.append(f"{total}", style=f"bold {COLORS['info']}")
        stats.append(f"  │  {ICONS['check_mark']} Done: ", style=f"bold {COLORS['text']}")
        stats.append(f"{completed}", style=f"bold {COLORS['success']}")
        stats.append(f"  │  {ICONS['clock']} Pending: ", style=f"bold {COLORS['text']}")
        stats.append(f"{pending}", style=f"bold {COLORS['warning']}")
        
        self.console.print(Panel(Align.center(stats), border_style=COLORS['secondary'], 
                                  box=box.DOUBLE_EDGE))
        self.console.print()
    
    def display_menu(self) -> None:
        """Display main menu options."""
        menu = Table.grid(padding=(0, 4))
        menu.add_column(justify="center")
        menu.add_column(justify="center")
        menu.add_column(justify="center")
        
        menu.add_row(
            Text(f"[1] {ICONS['plus']} Add", style=f"bold {COLORS['success']}"),
            Text(f"[2] {ICONS['list']} View All", style=f"bold {COLORS['info']}"),
            Text(f"[3] {ICONS['pencil']} Update", style=f"bold {COLORS['warning']}"),
        )
        menu.add_row(
            Text(f"[4] {ICONS['trash']} Delete", style=f"bold {COLORS['danger']}"),
            Text(f"[5] {ICONS['check_mark']} Toggle", style=f"bold {COLORS['accent']}"),
            Text(f"[6] {ICONS['sparkle']} Pending", style=f"bold {COLORS['secondary']}"),
        )
        menu.add_row(
            Text(f"[7] ⭐ Completed", style=f"bold {COLORS['muted']}"),
            Text(f"[8] 🔥 Clear Done", style=f"bold {COLORS['muted']}"),
            Text(f"[0] {ICONS['wave']} Exit", style=f"bold {COLORS['danger']}"),
        )
        
        self.console.print(Panel(Align.center(menu), title=f"[bold {COLORS['primary']}]✨ MENU ✨[/]",
                                  border_style=COLORS['primary'], box=box.ROUNDED))
        self.console.print()
```

---

## Key Rich Patterns Used

### 1. Table.grid() for Layouts
```python
grid = Table.grid(padding=(0, 4))
grid.add_column(justify="center")
grid.add_row(Text("content", style="bold green"))
```

### 2. Panel for Bordered Boxes
```python
Panel(content, title="Title", border_style="blue", box=box.ROUNDED)
```

### 3. Align for Centering
```python
Align.center(content)
```

### 4. Text with Multiple Styles
```python
text = Text()
text.append("Label: ", style="bold")
text.append("Value", style="green")
```
