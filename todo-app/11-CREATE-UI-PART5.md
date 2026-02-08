# 🎨 Create UI Module - Part 5: Main Loop

## Section 6: Main Application Loop

Add these final methods to complete `ui.py`:

```python
    def display_goodbye(self) -> None:
        """Display exit message."""
        msg = f"""
{ICONS['wave']} Thank you for using Todo App!
{ICONS['sparkle']} Stay productive! {ICONS['rocket']}
        """
        self.console.print(Panel(
            Align.center(Text(msg, style=f"bold {COLORS['primary']}")),
            border_style=COLORS['accent'], box=box.DOUBLE_EDGE
        ))
    
    def run(self) -> None:
        """Main application loop."""
        while True:
            try:
                self.clear_screen()
                self.display_header()
                self.display_menu()
                
                choice = self.get_menu_choice()
                self.console.print()
                
                if choice == "0":
                    self.display_goodbye()
                    break
                elif choice == "1":
                    self.action_add_task()
                elif choice == "2":
                    self.action_view_all_tasks()
                elif choice == "3":
                    self.action_update_task()
                elif choice == "4":
                    self.action_delete_task()
                elif choice == "5":
                    self.action_toggle_complete()
                elif choice == "6":
                    self.action_view_pending()
                elif choice == "7":
                    self.action_view_completed()
                elif choice == "8":
                    self.action_clear_completed()
                
                self.wait_for_key()
            
            except KeyboardInterrupt:
                self.console.print()
                self.display_goodbye()
                break
            except Exception as e:
                self.display_error(f"Error: {str(e)}")
                self.wait_for_key()


def main():
    """Entry point."""
    ui = TodoUI()
    ui.run()


if __name__ == "__main__":
    main()
```

---

## Complete File Structure

The complete `ui.py` file should have:

```
1. Imports (os, datetime, typing, rich components)
2. COLORS dictionary
3. ICONS dictionary
4. TodoUI class with methods:
   - __init__
   - clear_screen
   - display_header
   - display_menu
   - display_tasks_table
   - display_success/error/info
   - get_menu_choice
   - get_task_input
   - get_task_id
   - confirm_action
   - wait_for_key
   - action_add_task
   - action_view_all_tasks
   - action_view_pending
   - action_view_completed
   - action_update_task
   - action_delete_task
   - action_toggle_complete
   - action_clear_completed
   - display_goodbye
   - run
5. main() function
6. if __name__ == "__main__": main()
```

---

## Menu-to-Action Mapping

| Menu Key | Method Called |
|----------|---------------|
| 0 | Exit loop |
| 1 | `action_add_task()` |
| 2 | `action_view_all_tasks()` |
| 3 | `action_update_task()` |
| 4 | `action_delete_task()` |
| 5 | `action_toggle_complete()` |
| 6 | `action_view_pending()` |
| 7 | `action_view_completed()` |
| 8 | `action_clear_completed()` |

---

## Test the UI Module

```bash
uv run python -c "
import sys; sys.path.insert(0, 'src')
from todo_app.ui import TodoUI
print('✓ UI module imports successfully!')
print('✓ To run the full app: uv run main.py')
"
```
