# In-Memory Todo CLI

A simple command-line interface for managing todo items in memory only (no persistence).

## Features

- **Command-line interface**: Traditional command-line interface (add, list, complete, delete)
- **Interactive mode**: Persistent menu-based interface for session-based todo management
- **In-memory storage only**: No file persistence between executions (command-line) or between sessions (interactive)

## Usage

### Command-Line Interface

#### Add a new todo item:
```bash
python todo.py add "Description of the task"
```

#### List all todo items:
```bash
python todo.py list
```

#### Mark a todo item as completed:
```bash
python todo.py complete 1
```

#### Delete a todo item:
```bash
python todo.py delete 1
```

### Interactive Mode

#### Start the interactive application:
```bash
python todo_interactive.py
```

The interactive mode provides a persistent menu system where you can:
- Add, list, complete, and delete todos
- Maintain todos in memory during the session
- Navigate with numbered menu options
- Exit when finished

### Enhanced Interactive Mode

#### Start the enhanced interactive application:
```bash
python todo_enhanced.py
```

The enhanced interactive mode provides a persistent menu system with stable numbering (1-7) where you can:
- 1) Add task: Create new tasks with title and description
- 2) View tasks: Display all tasks in "ID → Title → Description → Status" format
- 3) Update task: Modify title, description, or both
- 4) Delete task: Remove tasks from the list
- 5) Toggle task complete/incomplete: Reversibly change completion status
- 6) Exit: Quit the application
- 7) Help: Show help information

## Examples

```bash
# Add todos
python todo.py add "Buy groceries"
python todo.py add "Walk the dog"
python todo.py add "Finish project"

# List all todos
python todo.py list

# Complete a todo (ID 2)
python todo.py complete 2

# Delete a todo (ID 1)
python todo.py delete 1
```

## Project Structure

```
.
├── todo.py                 # Command-line executable
├── todo_interactive.py     # Interactive mode executable
├── todo_enhanced.py        # Enhanced interactive mode executable
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── main.py         # CLI entry point (supports all modes)
│       ├── models.py       # TaskItem and TaskList models
│       ├── cli.py          # CLI command handlers
│       └── menu.py         # Enhanced menu system
├── tests/
│   ├── test_todo.py                    # Original unit tests
│   └── test_enhanced_interactive_todo.py # Enhanced interactive unit tests
└── specs/
    └── todo/
        ├── spec.md                      # Original feature specification
        ├── spec_interactive.md          # Interactive feature specification
        ├── spec_interactive_enhanced.md # Enhanced interactive feature specification
        ├── plan.md                      # Original implementation plan
        ├── plan_interactive.md          # Interactive implementation plan
        ├── plan_interactive_enhanced.md # Enhanced interactive implementation plan
        ├── tasks.md                     # Original task breakdown
        ├── tasks_interactive.md         # Interactive task breakdown
        └── tasks_interactive_enhanced.md # Enhanced interactive task breakdown
```

## Testing

To run the unit tests:
```bash
python tests/test_todo.py
```